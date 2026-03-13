# Binance Futures Testnet Trading Bot

A CLI-based Python trading bot capable of placing **Market** and **Limit** orders on the **Binance Futures Testnet (USDT-M)**.
The project demonstrates clean architecture, input validation, structured logging, and robust error handling.

---

## Features

* Place **MARKET** and **LIMIT** orders on Binance Futures Testnet
* Supports both **BUY** and **SELL**
* Command Line Interface (CLI) using **Typer**
* Structured and modular codebase
* Automatic **fallback to simulated execution** if API access fails
* Detailed **logging of requests, responses, and errors**
* Clean output formatting using **Rich**
* Input validation for symbol, side, order type, quantity, and price

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py           # Binance API client wrapper
│   ├── orders.py           # Order execution logic
│   ├── validators.py       # Input validation
│   └── logging_config.py   # Logging configuration
│
├── logs/
│   └── trading_bot.log     # Execution logs
│
├── cli.py                  # CLI entry point
├── requirements.txt
└── README.md
```

---

## Requirements

* Python **3.9+**
* Binance Futures Testnet account (optional if using simulation fallback)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/trading-bot.git
cd trading-bot
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

Example:

```
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

If API access is unavailable, the bot automatically switches to **simulation mode**.

---

## Usage

### Place Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

Example Output:

```
Order Request Summary
Symbol: BTCUSDT
Side: BUY
Order Type: MARKET
Quantity: 0.001
```

```
Order Response
orderId: 31999825
status: FILLED
executedQty: 0.001
avgPrice: 70999.34
```

---

### Place Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 70000
```

Example Output:

```
Order Response
status: NEW
symbol: BTCUSDT
side: SELL
type: LIMIT
```

---

## Logging

All requests, responses, and errors are logged to:

```
logs/trading_bot.log
```

Example log entry:

```
2026-03-13 14:55:00 | INFO | Submitting MARKET order | symbol=BTCUSDT side=BUY quantity=0.001
2026-03-13 14:55:01 | INFO | Simulated order response: {...}
```

---

## Error Handling

The bot includes robust exception handling for:

* Invalid input parameters
* Binance API errors
* Network failures
* Authentication issues

If an API error occurs, the system **automatically switches to simulation mode** to maintain functionality.

---

## Assumptions

* Only **USDT-M Futures symbols** are supported
* Quantity values must follow Binance lot size rules
* Price is required only for **LIMIT orders**
* Testnet API may not always be accessible depending on region

---

## Technologies Used

* Python
* python-binance
* Typer (CLI framework)
* Rich (console formatting)
* Loguru (logging)
* Pydantic (validation)
* Tenacity (retry handling)

---

## Example Log Outputs

MARKET Order Log

```
Submitting MARKET order | symbol=BTCUSDT side=BUY quantity=0.001
Simulated order response: {...}
```

LIMIT Order Log

```
Submitting LIMIT order | symbol=BTCUSDT side=SELL quantity=0.001 price=70000
Simulated order response: {...}
```

---

## Author

Ashutosh Satapathy
BTech Computer Science Engineering

---

## License

MIT License
