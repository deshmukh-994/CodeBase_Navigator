_orders = []


def save_order(user_id: int, items: list[dict], total: float) -> None:
    _orders.append({"user_id": user_id, "items": items, "total": total})
