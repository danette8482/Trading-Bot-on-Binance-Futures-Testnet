import os

from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

_client = None


def get_client() -> Client:
    global _client
    if _client is not None:
        return _client

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_SECRET_KEY")

    if not api_key or not api_secret:
        raise EnvironmentError(
            "Missing BINANCE_API_KEY or BINANCE_SECRET_KEY. "
            "Create a .env file in the project root (see .env.example)."
        )

    _client = Client(api_key, api_secret, testnet=True)
    _client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    return _client
