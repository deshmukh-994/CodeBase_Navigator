from . import repository, legacy_flow


def process_order(user_id: int, items: list[dict]) -> None:
    total = 0
    for item in items:
        total += item.get("price", 0) * item.get("qty", 1)
    repository.save_order(user_id, items, total)
    legacy_flow.sync_legacy_system(user_id, total)
