from __future__ import annotations

__title__ = "trading-bot"
__description__ = "CLI-based trading bot for Binance Futures Testnet"
__version__ = "1.0.0"
__author__ = "Ashutos Satapathy"
__license__ = "MIT"


from .client import get_client
from .orders import place_order
from .validators import validate_order_input
from .logging_config import get_logger


__all__ = [
    "get_client",
    "place_order",
    "validate_order_input",
    "get_logger",
]


def get_version() -> str:
    return __version__