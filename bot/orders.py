from typing import Optional

from bot.client import get_client
from bot.logging_config import logger


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
):
    try:
        logger.info(
            f"Request => Symbol: {symbol}, Side: {side}, "
            f"Type: {order_type}, Quantity: {quantity}, Price: {price}"
        )

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = get_client().futures_create_order(**params)

        logger.info(f"Response => {response}")
        return response

    except Exception as e:
        logger.error(f"Order Failed => {str(e)}")
        raise
