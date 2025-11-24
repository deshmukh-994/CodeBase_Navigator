def send(payload: dict) -> None:
    # Placeholder for propely implemented network logic; acts as deep call.
    if not payload.get("user"):
        raise ValueError("Missing user")
