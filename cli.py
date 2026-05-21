import argparse
import sys

from bot.orders import place_order
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Place MARKET or LIMIT orders on Binance Futures Testnet (USDT-M)."
    )
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Limit price (required for LIMIT)")

    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.price, order_type)

        print("\n===== ORDER REQUEST =====")
        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {args.quantity}")
        if args.price is not None:
            print(f"Price    : {args.price}")

        response = place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=args.quantity,
            price=args.price,
        )

        print("\n===== ORDER RESPONSE =====")
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        avg_price = response.get("avgPrice")
        if avg_price is not None and float(avg_price or 0) > 0:
            print(f"Avg Price    : {avg_price}")

        print("\nOrder placed successfully.")
        return 0

    except Exception as e:
        print(f"\nError: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
