from services.user_service import create_user

def create_user_handler(payload: dict):
    name = payload.get("name") or "Unknown"
    email = payload.get("email")
    user = create_user(name=name, email=email)
    return {"id": user["id"], "name": user["name"]}
