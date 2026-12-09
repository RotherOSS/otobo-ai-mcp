import json
from typing import Any, Literal

import otobo

import domain.update_ticket

from mcp.server.auth.middleware.auth_context import get_access_token


@otobo.tool(
    confirmation = domain.update_ticket.confirmation,
    annotations = {
        "title"           : "Update ticket",
        "readOnlyHint"    : False,
        "idempotentHint"  : False,
        "destructiveHint" : True,
        "openWorldHint"   : True,
    }
)
def update_ticket(ticket_id: int, state: str | None = None, priority: str | None = None, lock: Literal["lock", "unlock"] | None = None, pending_time: str | None = None, dynamic_fields: dict[str, Any] | None = None, article: Literal["note", "reply"] | None = None, subject: str | None = None, body: str | None = None, to: str | None = None) -> str:

    """
    Updates an OTOBO ticket: state, priority, lock, pending time and dynamic fields,
    and adds an article.
    Only the given attributes are changed.

    Args:
        state: state name
        priority: priority name
        lock: lock or unlock the ticket
        pending_time: pending time as YYYY-MM-DD HH:MM, only together with a pending state
        dynamic_fields: values of dynamic fields by field name, the value type depends on the field
        article: add a note, internal, or a reply, sent to the customer by email
        subject: subject of the article
        body: plain text of the article
        to: recipient of a reply
    """

    raw = domain.update_ticket.do_update_ticket(
        ticket_id,
        state,
        priority,
        lock,
        pending_time,
        dynamic_fields,
        article,
        subject,
        body,
        to,
        bearer = get_access_token().token
    )

    return json.dumps(raw, sort_keys=True)
