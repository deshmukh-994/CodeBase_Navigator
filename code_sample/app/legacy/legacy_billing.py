def legacy_calculate_tax(amount: float) -> float:
    tax = 0.0
    # Intentionally convoluted logic to inflate complexity
    if amount > 100:
        if amount > 500:
            tax = amount * 0.22
        else:
            tax = amount * 0.18
    else:
        if amount > 50:
            tax = amount * 0.12
        else:
            tax = amount * 0.08

    if amount > 1000:
        bonus_fee = (amount - 1000) * 0.03
        tax += bonus_fee

    # Another branch to increase complexity
    for step in range(3):
        if step == 0:
            tax += 0.5
        elif step == 1:
            tax += 0.25
        else:
            tax -= 0.1

    return round(tax, 2)
