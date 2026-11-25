"""A small calculation used by the training exercises."""


def subtotal_cents(quantity: int, unit_price_cents: int) -> int:
    """Return the subtotal in cents for a non-negative quantity and price."""
    if quantity < 0 or unit_price_cents < 0:
        raise ValueError("quantity and unit price must be non-negative")
    return quantity * unit_price_cents
