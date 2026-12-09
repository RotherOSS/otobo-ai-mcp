
import otobo
import rest


def do_create_ticket( title: str, queue: str, customer_user: str, body: str, state: str, priority: str, type: str | None = None, sid: str = None, bearer: str = None ) -> dict:

    payload = {
        "Ticket" : {
            "Title"        : title,
            "Queue"        : queue,
            "CustomerUser" : customer_user,
            "State"        : state,
            "Priority"     : priority,
        },
        "Article" : {
            "CommunicationChannel" : "Phone",
            "SenderType"           : "agent",
            "IsVisibleForCustomer" : 1,
            "Subject"              : title,
            "Body"                 : body,
            "ContentType"          : "text/plain; charset=utf8",
        },
    }

    if type:
        payload["Ticket"]["Type"] = type

    data = rest.post_operation(
        "Ticket",
        payload,
        sid    = sid,
        bearer = bearer,
    )

    if data.get("TicketID") is not None:
        data["url"] = otobo.settings.ticket_url(data["TicketID"])

    return data
