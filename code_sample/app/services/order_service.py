from utils.logger import log_info
from utils.validators import validate_amount
from legacy.legacy_billing import legacy_calculate_tax

def process_order(order_id: int, amount: float) -> dict:
    validate_amount(amount)
    total = amount + legacy_calculate_tax(amount)
    log_info(f"Processed order {order_id} with total {total}")
    return {"order_id": order_id, "total": total}
