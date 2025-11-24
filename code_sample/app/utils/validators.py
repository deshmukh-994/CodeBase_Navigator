def validate_amount(amount: float) -> None:
    if amount <= 0:
        raise ValueError("amount must be greater than zero")
