import json

import otobo

import domain.create_ticket

from mcp.server.auth.middleware.auth_context import get_access_token


@otobo.tool(
    confirmation = "Create ticket '{title}' for customer '{customer_user}' in queue '{queue}'?",
    annotations = {
        "title"           : "Create ticket",
        "readOnlyHint"    : False,
        "idempotentHint"  : False,
        "destructiveHint" : False,
        "openWorldHint"   : False,
    }
)
def create_ticket(title: str, queue: str, customer_user: str, body: str, state: str = "new", priority: str = "3 normal", type: str | None = None) -> str:

    """
    Creates an OTOBO ticket with a first article visible to the customer.
    Returns the ID, number and url of the ticket.

    Args:
        title: title of the ticket and subject of the article
        queue: queue name
        customer_user: login or email address of the customer user
        body: plain text of the article
        type: ticket type, required if ticket types are enabled in OTOBO
    """

    raw = domain.create_ticket.do_create_ticket(
        title,
        queue,
        customer_user,
        body,
        state,
        priority,
        type,
        bearer = get_access_token().token
    )

    return json.dumps(raw, sort_keys=True)
