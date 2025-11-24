from api.routes_health import health_check
from api.routes_users import create_user_handler
from services.order_service import process_order
from utils.logger import log_info

def bootstrap():
    log_info("Starting Sample App B")
    health = health_check()
    log_info(f"Health: {health['status']}")
    create_user_handler({"name": "Kartik", "email": "kartik@example.com"})
    process_order(order_id=42, amount=199.99)

if __name__ == "__main__":
    bootstrap()
