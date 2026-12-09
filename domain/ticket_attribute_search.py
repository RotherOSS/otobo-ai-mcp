
import rest


def do_ticket_attribute_search( title: str | None, queues: list[str] | None, states: list[str] | None, state_type: str | None, priorities: list[str] | None, types: list[str] | None, customer_user: str | None, customer_id: str | None, created_after: str | None, created_before: str | None, limit: int, sid: str = None, bearer: str = None ) -> dict:

    payload = {
        "Title"                     : title,
        "Queues"                    : queues,
        "States"                    : states,
        "StateType"                 : state_type,
        "Priorities"                : priorities,
        "Types"                     : types,
        "CustomerUserLogin"         : customer_user,
        "CustomerID"                : customer_id,
        "TicketCreateTimeNewerDate" : created_after,
        "TicketCreateTimeOlderDate" : created_before,
        "Limit"                     : limit,
    }

    data = rest.get_operation(
        "TicketSearch",
        { key: value for key, value in payload.items() if value },
        sid    = sid,
        bearer = bearer,
    )

    return { "ticket_ids" : data.get("TicketID") or [] }
