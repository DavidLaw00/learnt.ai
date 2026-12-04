"""Builds the Embed waitlist emails for Postmark, plus the calendar invite.

Run: python3 waitlist-emails-build.py <output-dir>
Writes one JSON payload and one HTML preview per template, and invite.ics /
invite-attachments.json (the Postmark Attachments array Bubble sends with the
welcome email).

After changing the Zoom details, rerun, then update the Postmark templates and
the attachments value in Bubble's embed_waitlist_join workflow.
"""
import base64
import json
import sys
from datetime import datetime, timezone
from urllib.parse import quote, urlencode

ZOOM = "https://us06web.zoom.us/j/83722716303"
MEETING_ID = "837 2271 6303"
PASSCODE = ""  # The meeting has no passcode; leave empty to omit the passcode line
PRIVACY = "https://learnt.ai/privacy"
# Swap for the Embed wordmark once it is hosted (set LOGO_W/LOGO_H to keep its shape)
LOGO_W, LOGO_H = 56, 56
LOGO = "https://s3.amazonaws.com/appforest_uf/f1783938250794x616214934747474300/Untitled%20%28300%20x%20300%20px%29%20%281%29.png"

START_UTC = "20270112T143000Z"
END_UTC = "20270112T153000Z"

# ---------- Calendar event ----------
EVENT_TITLE = "Embed by Learnt.ai: live launch and group demo"
ZOOM_LINES = [f"Join Zoom: {ZOOM}", f"Meeting ID: {MEETING_ID}"] + ([f"Passcode: {PASSCODE}"] if PASSCODE else [])
EVENT_INTRO = (
    "Embed by Learnt.ai goes live today. Join Aidan Brooks on Zoom for a group demo with everyone "
    "on the waiting list. We'll introduce the new site and show you how Embed works."
)
# From Dave's comms pack (4 Dec 2026). (bold lead-in, rest of the line)
EVENT_POINTS = [
    ("Capability that's known, not assumed.",
     "See who can do what matters, across every site and team, before it's put to the test."),
    ("Keeping what matters fresh.",
     "What isn't used fades, quietly. Embed keeps it ready for the moment it counts."),
    ("Beyond the completion record.",
     "See who can apply it on a busy Tuesday, not just who sat the course."),
    ("Keeping pace with change.",
     "As work changes, your people's capability keeps up."),
    ("Respecting your people's time.",
     "No more than 3 minutes a week, built from what you already have and live the same day."),
]
EVENT_SHOW = (
    "We'll show you how Embed keeps what matters fresh in no more than 3 minutes a week. "
    "You'll also see the live view of who can do what, where capability is strong and where it needs support."
)
EVENT_FREE = "Start with 25 people, free."
EVENT_QUESTIONS = "Questions before then? Email hello@learnt.ai"

# Plain text, for calendars that don't show formatting (the .ics DESCRIPTION)
EVENT_DETAILS = "\n".join(
    [EVENT_INTRO, "", "What Embed is built for:"]
    + [f"• {b} {t}" for b, t in EVENT_POINTS]
    + ["", EVENT_SHOW, EVENT_FREE, "", *ZOOM_LINES, "", EVENT_QUESTIONS]
)

# Simple HTML, for Google Calendar, Outlook and the .ics X-ALT-DESC
EVENT_DETAILS_HTML = (
    f"{EVENT_INTRO}<br><br>"
    "<b>What Embed is built for:</b>"
    "<ul>" + "".join(f"<li><b>{b}</b> {t}</li>" for b, t in EVENT_POINTS) + "</ul>"
    f"{EVENT_SHOW}<br><b>{EVENT_FREE}</b><br><br>"
    f'Join Zoom: <a href="{ZOOM}">{ZOOM}</a><br>'
    + "<br>".join(ZOOM_LINES[1:])
    + f"<br><br>{EVENT_QUESTIONS}"
)

GOOGLE = "https://calendar.google.com/calendar/render?" + urlencode(
    {
        "action": "TEMPLATE",
        "text": EVENT_TITLE,
        "dates": f"{START_UTC}/{END_UTC}",
        "details": EVENT_DETAILS_HTML,
        "location": ZOOM,
    },
    quote_via=quote,
    safe="/",
)
OUTLOOK = "https://outlook.office.com/calendar/0/deeplink/compose?" + urlencode(
    {
        "path": "/calendar/action/compose",
        "rru": "addevent",
        "subject": EVENT_TITLE,
        "startdt": "2027-01-12T14:30:00Z",
        "enddt": "2027-01-12T15:30:00Z",
        "body": EVENT_DETAILS_HTML,
        "location": ZOOM,
    },
    quote_via=quote,
)


def ics_escape(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def ics_fold(line):
    out, b = [], line.encode("utf-8")
    while len(b) > 73:
        cut = 73
        while (b[cut] & 0xC0) == 0x80:  # don't split a UTF-8 character
            cut -= 1
        out.append(b[:cut].decode("utf-8"))
        b = b[cut:]
    out.append(b.decode("utf-8"))
    return "\r\n ".join(out)


ICS = "\r\n".join(
    ics_fold(l)
    for l in [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Learnt.ai//Embed launch//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "BEGIN:VEVENT",
        "UID:embed-launch-20270112@learnt.ai",
        "DTSTAMP:" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
        f"DTSTART:{START_UTC}",
        f"DTEND:{END_UTC}",
        "SUMMARY:" + ics_escape(EVENT_TITLE),
        "DESCRIPTION:" + ics_escape(EVENT_DETAILS),
        "X-ALT-DESC;FMTTYPE=text/html:"
        + ics_escape(f"<html><body>{EVENT_DETAILS_HTML}</body></html>"),
        "LOCATION:" + ics_escape(ZOOM),
        "URL:" + ZOOM,
        "BEGIN:VALARM",
        "ACTION:DISPLAY",
        "DESCRIPTION:" + ics_escape(EVENT_TITLE),
        "TRIGGER:-PT15M",
        "END:VALARM",
        "END:VEVENT",
        "END:VCALENDAR",
    ]
) + "\r\n"

ATTACHMENTS = [
    {
        "Name": "Embed launch - 12 January.ics",
        "Content": base64.b64encode(ICS.encode("utf-8")).decode("ascii"),
        "ContentType": "text/calendar",
    }
]

# ---------- HTML helpers ----------
TEXT = "font-family:Arial,Helvetica,sans-serif;color:#173F57;font-size:16px;line-height:25px;text-align:left;"
LINK = "color:#39A2AE;text-decoration:underline;"


def row(inner, pad="20px 0 0 0", extra=""):
    return f'  <tr>\n    <td style="padding:{pad};{extra}">\n      {inner}\n    </td>\n  </tr>\n'


def button(href, label, bg="#0C577A"):
    return (
        '<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="display:inline-table;margin:0 10px 10px 0;">'
        f'<tr><td bgcolor="{bg}" style="border-radius:6px;">'
        f'<a href="{href}" target="_blank" style="display:inline-block;padding:12px 24px;font-family:Arial,Helvetica,sans-serif;'
        f'font-size:16px;line-height:20px;font-weight:bold;color:#FFFFFF !important;text-decoration:none;">'
        f'<span style="color:#FFFFFF;">{label}</span></a></td></tr></table>'
    )


def logo():
    return row(
        f'<img src="{LOGO}" width="{LOGO_W}" height="{LOGO_H}" alt="Embed" '
        f'style="display:block;width:{LOGO_W}px;height:{LOGO_H}px;border:0;">',
        pad="0 0 28px 0",
    )


def headline(text):
    return row(text, pad="0", extra="font-size:21px;line-height:29px;font-weight:bold;color:#0C577A;")


def zoom_details(size="14px"):
    lines = [f"Meeting ID {MEETING_ID}"] + ([f"Passcode {PASSCODE}"] if PASSCODE else [])
    return "<br>".join(lines)


def footer():
    return row(
        '<hr style="border:0;border-top:1px solid #E3EBEF;margin:0 0 18px 0;">'
        "You're getting this because you joined the Embed waiting list at learnt.ai. "
        f'You can <a href="{{{{{{ pm:unsubscribe }}}}}}" target="_blank" style="color:#5D7483;text-decoration:underline;">unsubscribe</a> at any time. '
        f'Read our <a href="{PRIVACY}" target="_blank" style="color:#5D7483;text-decoration:underline;">privacy policy</a>.',
        pad="32px 0 0 0",
        extra="font-size:12px;line-height:18px;color:#7A8E99;",
    )


def wrap(rows):
    return (
        f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="{TEXT}">\n'
        + "".join(rows)
        + "</table>\n"
    )


TEXT_ZOOM = f"Meeting ID {MEETING_ID}" + (f"\nPasscode {PASSCODE}" if PASSCODE else "")
TEXT_FOOTER = (
    "\n\n---\nYou're getting this because you joined the Embed waiting list at learnt.ai.\n"
    "Unsubscribe: {{{ pm:unsubscribe }}}\n"
    f"Privacy policy: {PRIVACY}\n"
)

# ---------- 1. Welcome ----------
welcome_html = wrap(
    [
        logo(),
        headline("We're so excited about 12 January, and you'll be one of the first in."),
        row(
            "On launch day we'll run a live group demo for everyone on the waiting list. We'll introduce the new site and show you how Embed works. "
            "When you're ready, you'll be up and running in about 20 minutes, building capability from the training you already have. "
            "The first 25 places are free."
        ),
        row(
            '<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">'
            '<tr><td bgcolor="#F2F7F9" style="background-color:#F2F7F9;border-left:4px solid #FFAA33;padding:20px 24px;border-radius:4px;">'
            '<div style="font-size:13px;line-height:18px;font-weight:bold;letter-spacing:1px;color:#0C577A;">JOIN US LIVE TO GET STARTED</div>'
            '<div style="padding-top:10px;font-size:20px;line-height:26px;font-weight:bold;color:#0C577A;">Tuesday 12 January 2027</div>'
            '<div style="padding-top:4px;font-size:16px;line-height:24px;">2:30pm GMT, on Zoom</div>'
            f'<div style="padding-top:10px;font-size:14px;line-height:21px;color:#5D7483;">'
            f'<a href="{ZOOM}" target="_blank" style="{LINK}">Zoom link</a><br>{zoom_details()}</div>'
            "</td></tr></table>",
            pad="28px 0 0 0",
        ),
        row("<em>Capability that's known, not assumed.</em>", pad="20px 0 0 0", extra="color:#0C577A;"),
        row(
            '<div style="font-size:14px;line-height:21px;color:#5D7483;padding-bottom:10px;">Add it to your calendar:</div>'
            + button(GOOGLE, "Add to Google Calendar")
            + button(OUTLOOK, "Add to Outlook")
            + '<div style="font-size:14px;line-height:21px;color:#5D7483;padding-top:4px;">'
            "Using Apple Calendar or something else? Open the invite attached to this email.</div>",
            pad="20px 0 0 0",
        ),
        row("Looking forward to working with you then,", pad="24px 0 0 0"),
        row("<strong>Aidan Brooks</strong><br>Co-founder, Embed by Learnt.ai", pad="8px 0 0 0"),
        footer(),
    ]
)
welcome_text = (
    "We're so excited about 12 January, and you'll be one of the first in.\n\n"
    "On launch day we'll run a live group demo for everyone on the waiting list. We'll introduce the new site and show you how Embed works. "
    "When you're ready, you'll be up and running in about 20 minutes, building capability from the training you already have. "
    "The first 25 places are free.\n\n"
    "JOIN US LIVE TO GET STARTED\n"
    "Tuesday 12 January 2027\n"
    "2:30pm GMT, on Zoom\n"
    f"Zoom link: {ZOOM}\n{TEXT_ZOOM}\n\n"
    "Capability that's known, not assumed.\n\n"
    f"Add to Google Calendar: {GOOGLE}\n\n"
    f"Add to Outlook: {OUTLOOK}\n\n"
    "Using Apple Calendar or something else? Open the invite attached to this email.\n\n"
    "Looking forward to working with you then,\n"
    "Aidan Brooks\n"
    "Co-founder, Embed by Learnt.ai" + TEXT_FOOTER
)


# ---------- 2 and 3. Reminders ----------
def reminder(opening, middle, signoff):
    html = wrap(
        [
            logo(),
            headline(opening),
            row(middle),
            row(button(ZOOM, "Join the Zoom"), pad="28px 0 0 0"),
            row(
                f'If the button does not work, use this link: <a href="{ZOOM}" target="_blank" style="{LINK}">{ZOOM}</a>',
                pad="14px 0 0 0",
                extra="font-size:14px;line-height:21px;color:#5D7483;word-break:break-all;",
            ),
            row(signoff, pad="24px 0 0 0"),
            row("Aidan", pad="8px 0 0 0"),
            row(zoom_details(), pad="20px 0 0 0", extra="font-size:14px;line-height:21px;color:#5D7483;"),
            footer(),
        ]
    )
    text = f"{opening}\n\n{middle}\n\nJoin the Zoom: {ZOOM}\n\n{signoff}\nAidan\n\n{TEXT_ZOOM}" + TEXT_FOOTER
    return html, text


day_html, day_text = reminder(
    "Tomorrow's the day. Embed goes live and your free seat will be ready.",
    "Join us at 2:30pm UK on Tuesday 12 January for a live group demo. We'll introduce the new site and show you how Embed works, so you can get started straight after.",
    "See you tomorrow,",
)
hour_html, hour_text = reminder(
    "Today's the day. Embed is live and your free seat is ready.",
    "Join us at 2:30pm UK for a live group demo. We'll introduce the new site and show you how Embed works, so you can get started straight after.",
    "See you shortly,",
)

templates = [
    {"Name": "Embed_Waitlist_Welcome", "Alias": "embed-waitlist-welcome",
     "Subject": "You're in: join us live on 12 January", "HtmlBody": welcome_html, "TextBody": welcome_text},
    {"Name": "Embed_Waitlist_Reminder_Day_Before", "Alias": "embed-waitlist-reminder-day-before",
     "Subject": "Tomorrow at 2:30pm: Embed goes live", "HtmlBody": day_html, "TextBody": day_text},
    {"Name": "Embed_Waitlist_Reminder_Hour_Before", "Alias": "embed-waitlist-reminder-hour-before",
     "Subject": "Today's the day: we start at 2:30pm", "HtmlBody": hour_html, "TextBody": hour_text},
]

if __name__ == "__main__":
    out = sys.argv[1]
    for t in templates:
        t["TemplateType"] = "Standard"
        t["LayoutTemplate"] = "learnt.ai_embed"
        with open(f"{out}/{t['Alias']}.json", "w") as f:
            json.dump(t, f)
        with open(f"{out}/{t['Alias']}.html", "w") as f:
            f.write(t["HtmlBody"])
    with open(f"{out}/invite.ics", "w", newline="") as f:
        f.write(ICS)
    with open(f"{out}/invite-attachments.json", "w") as f:
        json.dump(ATTACHMENTS, f, separators=(",", ":"))
    print("google url length", len(GOOGLE), "outlook url length", len(OUTLOOK))
    print("attachments json length", len(json.dumps(ATTACHMENTS, separators=(",", ":"))))
