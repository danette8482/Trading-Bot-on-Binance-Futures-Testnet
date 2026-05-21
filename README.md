# Binance Futures Testnet Trading Bot

A small Python CLI that places **MARKET** and **LIMIT** orders on **Binance Futures Testnet (USDT-M)** with structured layers, logging, and input validation.

## Features

- MARKET and LIMIT orders (BUY / SELL)
- CLI via `argparse`
- Separated layers: client, orders, validators, logging
- Request/response logging to `logs/trading_bot.log`
- Validation and error handling for input and API failures

## Assumptions

- You use **Futures Testnet** API keys from [Binance Futures Testnet](https://testnet.binancefuture.com/) (not spot testnet keys).
- Testnet base URL: `https://testnet.binancefuture.com`
- Default margin mode and position mode on your testnet account are left as Binance defaults.
- Small quantities (e.g. `0.001` BTC) to avoid precision and margin issues.
- For LIMIT orders, price should be realistic relative to market (far prices may stay `NEW` with `executedQty` 0).

## Setup

### 1. Register on Futures Testnet

1. Go to [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Register / log in and create **API Key** + **Secret**
3. Fund testnet wallet via the testnet faucet if you see insufficient margin errors

### 2. Clone and install

```bash
cd Trading_bot
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Configure API keys

Copy the example env file and add your keys:

```bash
copy .env.example .env
```

Edit `.env`:

```env
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

**Never commit `.env` to GitHub.** It is listed in `.gitignore`.

## Project structure

```
Trading_bot/
  bot/
    __init__.py
    client.py          # Binance client wrapper (testnet URL)
    orders.py          # Order placement logic
    validators.py      # Input validation
    logging_config.py  # File logging setup
  cli.py               # CLI entry point
  logs/                # Created at runtime (gitignored)
  README.md
  requirements.txt
  .env.example
  .gitignore
```

## How to run

From the project root (with venv activated):

### MARKET order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

Adjust `--price` to a level near the current testnet market if you want a quicker fill.

## Example output

```
===== ORDER REQUEST =====
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001

===== ORDER RESPONSE =====
Order ID     : 12345678
Status       : FILLED
Executed Qty : 0.001
Avg Price    : 97500.50

Order placed successfully.
```

On failure:

```
Error: APIError(code=-2019): Margin is insufficient.
```

## Logging

Logs are written to:

```
logs/trading_bot.log
```

Each order logs the request parameters and API response (or errors).

For submission, run at least one MARKET and one LIMIT order, then include `logs/trading_bot.log` in your zip or attach excerpts in your repo README (the `logs/` folder is gitignored by default).

## Submission checklist

- [ ] MARKET order works on testnet
- [ ] LIMIT order works on testnet
- [ ] `logs/trading_bot.log` contains request/response entries
- [ ] `README.md` and `requirements.txt` included
- [ ] `.env` **not** uploaded
- [ ] Public GitHub repo (optional)

## Common errors

| Error | Fix |
|-------|-----|
| API key invalid | Use **Futures Testnet** keys; check `.env` names |
| Quantity precision | Use smaller quantity (e.g. `0.001`) |
| Insufficient margin | Add testnet USDT from faucet; reduce size |
| Price required | Add `--price` for LIMIT orders |

## License

Educational / assignment use.
