from services.order_service import process_order

def create_order_handler(order_id: int, amount: float):
    return process_order(order_id=order_id, amount=amount)
