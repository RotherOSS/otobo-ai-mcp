
import rest


def do_get_ticket(ticket_id: int, all_articles: bool = True, article_ids: list[int] | None = None, article_body: str = "Full", sid: str = None, bearer: str = None) -> dict:

    payload = {
        "AllArticles": "1" if all_articles else "0",
        "DynamicFields": "1",
        "Links" : [ "Ticket", "FAQ"  ],
        "ArticleBody": article_body,
    }

    if article_ids:
        payload["ArticleIDs"] = ",".join(str(article_id) for article_id in article_ids)


    data = rest.get_operation(
        "Ticket/" + str(ticket_id),
        payload,
        sid    = sid,
        bearer = bearer,
    )

    tickets = data.get("ticket", [])

    if isinstance(tickets, dict):
        return tickets

    if isinstance(tickets, list) and tickets:
        return tickets[0]

    return {}

