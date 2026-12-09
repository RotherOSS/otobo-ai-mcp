from mcp.server.fastmcp.exceptions import ToolError

import otobo

import domain.get_ticket_details

from mcp.server.auth.middleware.auth_context import get_access_token


@otobo.tool(
    annotations = {
        "title"           : "Get ticket details",
        "readOnlyHint"    : True,
        "idempotentHint"  : True,
        "destructiveHint" : False,
        "openWorldHint"   : False,
    }
)
def get_ticket_details(ticket_id: int) -> tuple[str, str | None]:

    """
    Returns an overview of an OTOBO ticket: the ticket with its dynamic fields, linked tickets and FAQ items, each with their url,
    and article_list, which lists its articles with a preview of their content.
    get_articles returns the content of the articles.
    """

    raw = domain.get_ticket_details.do_get_ticket(
        ticket_id,
        all_articles = True,
        article_body = "Preview",
        bearer       = get_access_token().token
    )

    if not raw:
        raise ToolError(f"Ticket {ticket_id} not found")

    return otobo.filter_ticket(raw)
