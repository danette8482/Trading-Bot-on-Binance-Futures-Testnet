def validate_side(side: str) -> str:
    side = side.upper()
    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL")
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in ("MARKET", "LIMIT"):
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type


def validate_quantity(quantity: float) -> None:
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")


from typing import Optional


def validate_price(price: Optional[float], order_type: str) -> None:
    if order_type == "LIMIT" and price is None:
        raise ValueError("Price is required for LIMIT order")
    if order_type == "LIMIT" and price is not None and price <= 0:
        raise ValueError("Price must be greater than 0 for LIMIT order")


def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if not symbol:
        raise ValueError("Symbol is required (e.g. BTCUSDT)")
    return symbol
