
from datetime import datetime
from typing import Any

import rest


def do_update_ticket( ticket_id: int, state: str | None, priority: str | None, lock: str | None, pending_time: str | None, dynamic_fields: dict[str, Any] | None, article: str | None, subject: str | None, body: str | None, to: str | None, sid: str = None, bearer: str = None ) -> dict:

    if pending_time and not state:
        raise ValueError("pending_time needs a pending state")

    if article and not (subject and body):
        raise ValueError("an article needs subject and body")

    # without To, OTOBO stores the reply without sending it
    if article == "reply" and not to:
        raise ValueError("a reply needs to")

    ticket = { key: value for key, value in { "State": state, "Priority": priority, "Lock": lock }.items() if value }

    if pending_time:
        try:
            time = datetime.strptime(pending_time, "%Y-%m-%d %H:%M")
        except ValueError:
            raise ValueError("pending_time must be given as YYYY-MM-DD HH:MM") from None
        ticket["PendingTime"] = { "Year": time.year, "Month": time.month, "Day": time.day, "Hour": time.hour, "Minute": time.minute }

    payload = {}

    if ticket:
        payload["Ticket"] = ticket

    if dynamic_fields:
        payload["DynamicField"] = [ { "Name": name, "Value": value } for name, value in dynamic_fields.items() ]

    if article == "note":
        payload["Article"] = {
            "CommunicationChannel" : "Internal",
            "SenderType"           : "agent",
            "IsVisibleForCustomer" : 0,
        }
    elif article == "reply":
        payload["Article"] = {
            "CommunicationChannel" : "Email",
            "SenderType"           : "agent",
            "IsVisibleForCustomer" : 1,
            "SendEmail"            : 1,
            "To"                   : to,
        }

    if article:
        payload["Article"].update({
            "Subject"     : subject,
            "Body"        : body,
            "ContentType" : "text/plain; charset=utf8",
        })

    return rest.put_operation(
        "Ticket/" + str(ticket_id),
        payload,
        sid    = sid,
        bearer = bearer,
    )


def confirmation( ticket_id: int, **arguments ) -> str:

    changes = "\n".join( f"{name}: {value}" for name, value in arguments.items() if value is not None and name != "otobo_sid" )

    return f"Update ticket {ticket_id}?\n{changes}"
