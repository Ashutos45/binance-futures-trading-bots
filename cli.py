import typer
from rich.console import Console
from rich.table import Table
from typing import Optional

from bot.validators import validate_order_input
from bot.orders import place_order
from bot.logging_config import get_logger


app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()
logger = get_logger()


def print_order_summary(symbol, side, order_type, quantity, price):

    table = Table(title="Order Request Summary")

    table.add_column("Field", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Symbol", symbol)
    table.add_row("Side", side)
    table.add_row("Order Type", order_type)
    table.add_row("Quantity", str(quantity))

    if price is not None:
        table.add_row("Price", str(price))

    console.print(table)


def print_order_response(response):

    table = Table(title="Order Response")

    table.add_column("Field", style="cyan")
    table.add_column("Value", style="green")

    for key, value in response.items():
        table.add_row(str(key), str(value))

    console.print(table)


@app.command()
def trade(
    symbol: str = typer.Option(..., help="Trading symbol e.g. BTCUSDT"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: Optional[float] = typer.Option(None, help="Price for LIMIT order"),
):
    try:

        validated = validate_order_input(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        print_order_summary(
            validated.symbol,
            validated.side,
            validated.order_type,
            validated.quantity,
            validated.price,
        )

        logger.info(
            f"Executing order | symbol={validated.symbol} "
            f"side={validated.side} "
            f"type={validated.order_type} "
            f"qty={validated.quantity} "
            f"price={validated.price}"
        )

        response = place_order(
            symbol=validated.symbol,
            side=validated.side,
            order_type=validated.order_type,
            quantity=validated.quantity,
            price=validated.price,
        )

        print_order_response(response)

        console.print("\n✅ Order executed successfully\n", style="bold green")

    except Exception as e:

        logger.error(f"Order execution failed: {e}")

        console.print("\n❌ Order failed\n", style="bold red")
        console.print(str(e))


if __name__ == "__main__":
    app()