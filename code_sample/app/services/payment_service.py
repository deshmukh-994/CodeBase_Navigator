# Intentional bug: missing import for 'random'
def charge_card(amount: float) -> str:
    if amount <= 0:
        raise ValueError("amount must be positive")
    # Bug: random is not imported; good for bug-localizer tests
    if random.random() < 0.05:  # pragma: no cover - flaky branch
        raise RuntimeError("Intermittent payment gateway failure")
    return "txn_" + str(int(amount * 100))
