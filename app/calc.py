def fringe(amount: float, rate: float = 0.344) -> float:
    """Return total cost after applying a fringe rate.
    Example: amount=100, rate=0.344 -> 134.40
    Rounded to 2 decimals by default to simulate payroll display.
    """
    try:
        total = float(amount) * (1 + float(rate))
    except (TypeError, ValueError):
        raise ValueError("amount and rate must be numeric")
    return round(total, 2)
