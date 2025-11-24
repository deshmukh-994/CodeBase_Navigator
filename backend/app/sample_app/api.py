from .services import order_service


def handle_order_event(event: dict) -> None:
    user_id = event.get("user_id")
    items = event.get("items", [])
    order_service.process_order(user_id, items)
