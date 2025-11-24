from . import legacy_gateway


def sync_legacy_system(user_id: int, total: float) -> None:
    # Intentionally silly, long-ish logic
    payload = {"user": user_id, "amount": total, "status": "NEW"}
    legacy_gateway.send(payload)
