import json
from typing import Literal

import otobo

import domain.ticket_attribute_search

from mcp.server.auth.middleware.auth_context import get_access_token


@otobo.tool(
    annotations = {
        "title"           : "Search tickets by attributes",
        "readOnlyHint"    : True,
        "idempotentHint"  : True,
        "destructiveHint" : False,
        "openWorldHint"   : False,
    }
)
def ticket_attribute_search(title: str | None = None, queues: list[str] | None = None, states: list[str] | None = None, state_type: Literal["Open", "Closed"] | None = None, priorities: list[str] | None = None, types: list[str] | None = None, customer_user: str | None = None, customer_id: str | None = None, created_after: str | None = None, created_before: str | None = None, limit: int = 10) -> str:

    """
    Searches OTOBO tickets by their attributes, the newest first.
    The attributes are combined with AND, the values of a list with OR.
    Returns {"ticket_ids": [ticket IDs]}, empty if none are found, get_ticket_details returns the tickets.

    Args:
        title: title of the ticket, use * as wildcard
        queues: queue names
        states: state names like new or open
        state_type: open or closed tickets
        priorities: priority names like 3 normal
        types: ticket type names
        customer_user: login of the customer user
        customer_id: ID of the customer
        created_after: tickets created after this time, as YYYY-MM-DD HH:MM:SS
        created_before: tickets created before this time, as YYYY-MM-DD HH:MM:SS
        limit: maximum number of tickets
    """

    raw = domain.ticket_attribute_search.do_ticket_attribute_search(
        title,
        queues,
        states,
        state_type,
        priorities,
        types,
        customer_user,
        customer_id,
        created_after,
        created_before,
        limit,
        bearer = get_access_token().token
    )

    return json.dumps(raw, sort_keys=True)
