"""Builds the three Embed waitlist templates as Postmark API payloads."""
import json
from urllib.parse import quote, urlencode

ZOOM = "https://us06web.zoom.us/j/83722716303?pwd=4v7P2nP9PINZTP2whxoRir1x4bIegt.1"
MEETING_ID = "837 2271 6303"
PRIVACY = "https://learnt.ai/embed-privacy"

EVENT_TITLE = "Embed by Learnt.ai: join us live to get started"
EVENT_DETAILS = (
    "Join us live on Zoom and we'll onboard your team together.\n\n"
    f"Join the Zoom: {ZOOM}\n"
    f"Meeting ID: {MEETING_ID}"
)

GOOGLE = "https://calendar.google.com/calendar/render?" + urlencode(
    {
        "action": "TEMPLATE",
        "text": EVENT_TITLE,
        "dates": "20270112T143000Z/20270112T153000Z",
        "details": EVENT_DETAILS,
        "location": ZOOM,
    },
    quote_via=quote,
)
OUTLOOK = "https://outlook.office.com/calendar/0/deeplink/compose?" + urlencode(
    {
        "path": "/calendar/action/compose",
        "rru": "addevent",
        "subject": EVENT_TITLE,
        "startdt": "2027-01-12T14:30:00Z",
        "enddt": "2027-01-12T15:30:00Z",
        "body": EVENT_DETAILS,
        "location": ZOOM,
    },
    quote_via=quote,
)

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


TEXT_FOOTER = (
    "\n\n---\nYou're getting this because you joined the Embed waiting list at learnt.ai.\n"
    "Unsubscribe: {{{ pm:unsubscribe }}}\n"
    f"Privacy policy: {PRIVACY}\n"
)

# ---------- 1. Welcome ----------
welcome_html = wrap(
    [
        row("We're so excited about 12 January, and you'll be one of the first in.", pad="0"),
        row(
            "On launch day you'll get free access to Embed and a live link to onboard your team. "
            "You'll be up and running in about 20 minutes, building capability from the training you already have. "
            "The first 25 places are free."
        ),
        row(
            '<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">'
            '<tr><td bgcolor="#F2F7F9" style="background-color:#F2F7F9;border-left:4px solid #FFAA33;padding:20px 24px;border-radius:4px;">'
            '<div style="font-size:13px;line-height:18px;font-weight:bold;letter-spacing:1px;color:#0C577A;">JOIN US LIVE TO GET STARTED</div>'
            '<div style="padding-top:10px;font-size:20px;line-height:26px;font-weight:bold;color:#0C577A;">Tuesday 12 January 2027</div>'
            '<div style="padding-top:4px;font-size:16px;line-height:24px;">2:30pm GMT, on Zoom</div>'
            "</td></tr></table>",
            pad="28px 0 0 0",
        ),
        row("<em>Capability that's known, not assumed.</em>", pad="20px 0 0 0", extra="color:#0C577A;"),
        row(
            '<div style="font-size:14px;line-height:21px;color:#5D7483;padding-bottom:10px;">Add it to your calendar:</div>'
            + button(GOOGLE, "Add to Google Calendar")
            + button(OUTLOOK, "Add to Outlook"),
            pad="20px 0 0 0",
        ),
        row("Looking forward to working with you then,", pad="20px 0 0 0"),
        row("<strong>Aidan Brooks</strong><br>Co-founder, Embed by Learnt.ai", pad="8px 0 0 0"),
        footer(),
    ]
)
welcome_text = (
    "We're so excited about 12 January, and you'll be one of the first in.\n\n"
    "On launch day you'll get free access to Embed and a live link to onboard your team. "
    "You'll be up and running in about 20 minutes, building capability from the training you already have. "
    "The first 25 places are free.\n\n"
    "JOIN US LIVE TO GET STARTED\n"
    "Tuesday 12 January 2027\n"
    "2:30pm GMT, on Zoom\n\n"
    "Capability that's known, not assumed.\n\n"
    f"Add to Google Calendar: {GOOGLE}\n\n"
    f"Add to Outlook: {OUTLOOK}\n\n"
    "Looking forward to working with you then,\n"
    "Aidan Brooks\n"
    "Co-founder, Embed by Learnt.ai" + TEXT_FOOTER
)


# ---------- 2 and 3. Reminders ----------
def reminder(opening, middle, signoff):
    html = wrap(
        [
            row(f"<strong>{opening}</strong>", pad="0", extra="font-size:18px;line-height:26px;color:#0C577A;"),
            row(middle),
            row(button(ZOOM, "Join the Zoom"), pad="28px 0 0 0"),
            row(
                f'If the button does not work, use this link: <a href="{ZOOM}" target="_blank" style="{LINK}">{ZOOM}</a>',
                pad="14px 0 0 0",
                extra="font-size:14px;line-height:21px;color:#5D7483;word-break:break-all;",
            ),
            row(signoff, pad="24px 0 0 0"),
            row("Aidan", pad="8px 0 0 0"),
            row(f"Meeting ID {MEETING_ID}", pad="20px 0 0 0", extra="font-size:14px;line-height:21px;color:#5D7483;"),
            footer(),
        ]
    )
    text = (
        f"{opening}\n\n{middle}\n\n"
        f"Join the Zoom: {ZOOM}\n\n"
        f"{signoff}\nAidan\n\n"
        f"Meeting ID {MEETING_ID}" + TEXT_FOOTER
    )
    return html, text


day_html, day_text = reminder(
    "Tomorrow's the day. Embed goes live and your free seat will be ready.",
    "Join us at 2:30pm UK on Tuesday 12 January and we'll onboard your team together. It takes about 20 minutes.",
    "See you tomorrow,",
)
hour_html, hour_text = reminder(
    "Today's the day. Embed is live and your free seat is ready.",
    "Join us at 2:30pm UK and we'll onboard your team together. It takes about 20 minutes.",
    "See you shortly,",
)

templates = [
    {
        "Name": "Embed_Waitlist_Welcome",
        "Alias": "embed-waitlist-welcome",
        "Subject": "You're in: join us live on 12 January",
        "HtmlBody": welcome_html,
        "TextBody": welcome_text,
    },
    {
        "Name": "Embed_Waitlist_Reminder_Day_Before",
        "Alias": "embed-waitlist-reminder-day-before",
        "Subject": "Tomorrow at 2:30pm: Embed goes live",
        "HtmlBody": day_html,
        "TextBody": day_text,
    },
    {
        "Name": "Embed_Waitlist_Reminder_Hour_Before",
        "Alias": "embed-waitlist-reminder-hour-before",
        "Subject": "Today's the day: we start at 2:30pm",
        "HtmlBody": hour_html,
        "TextBody": hour_text,
    },
]

if __name__ == "__main__":
    import sys

    out = sys.argv[1]
    for t in templates:
        t["TemplateType"] = "Standard"
        t["LayoutTemplate"] = "learnt.ai_embed"
        with open(f"{out}/{t['Alias']}.json", "w") as f:
            json.dump(t, f)
        with open(f"{out}/{t['Alias']}.html", "w") as f:
            f.write(t["HtmlBody"])
    print("google:", GOOGLE)
    print("outlook:", OUTLOOK)
