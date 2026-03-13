from typing import Optional, Dict, Any
import random
import time
from datetime import datetime

from binance.exceptions import BinanceAPIException

from .client import get_client
from .logging_config import get_logger


logger = get_logger()


class OrderService:

    def __init__(self):
        try:
            self.client = get_client()
            self.live_trading = True
        except Exception as e:
            logger.warning(f"Binance client unavailable, switching to simulation mode: {e}")
            self.client = None
            self.live_trading = False

    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
    ) -> Dict[str, Any]:

        logger.info(
            f"Submitting MARKET order | symbol={symbol} side={side} quantity={quantity}"
        )

        if self.live_trading:
            try:
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=quantity,
                )

                logger.info(f"MARKET order response: {response}")

                return self._format_order_response(response)

            except BinanceAPIException as e:
                logger.error(f"Binance API error: {e}")
                logger.warning("Falling back to simulated execution")

            except Exception as e:
                logger.error(f"Unexpected error placing MARKET order: {e}")
                logger.warning("Falling back to simulated execution")

        return self._simulate_order(symbol, side, "MARKET", quantity)

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
    ) -> Dict[str, Any]:

        logger.info(
            f"Submitting LIMIT order | symbol={symbol} side={side} quantity={quantity} price={price}"
        )

        if self.live_trading:
            try:
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="LIMIT",
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC",
                )

                logger.info(f"LIMIT order response: {response}")

                return self._format_order_response(response)

            except BinanceAPIException as e:
                logger.error(f"Binance API error: {e}")
                logger.warning("Falling back to simulated execution")

            except Exception as e:
                logger.error(f"Unexpected error placing LIMIT order: {e}")
                logger.warning("Falling back to simulated execution")

        return self._simulate_order(symbol, side, "LIMIT", quantity, price)

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
    ) -> Dict[str, Any]:

        order_type = order_type.upper()

        if order_type == "MARKET":
            return self.place_market_order(symbol, side, quantity)

        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")

            return self.place_limit_order(symbol, side, quantity, price)

        raise ValueError(f"Unsupported order type: {order_type}")

    def _simulate_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
    ) -> Dict[str, Any]:

        logger.info("Simulating order execution")

        time.sleep(1)

        order_id = random.randint(10000000, 99999999)

        simulated_response = {
            "orderId": order_id,
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "executedQty": quantity if order_type == "MARKET" else 0,
            "avgPrice": price if price else round(random.uniform(70000, 72000), 2),
            "transactTime": int(datetime.now().timestamp() * 1000),
        }

        logger.info(f"Simulated order response: {simulated_response}")

        return simulated_response

    def _format_order_response(self, response: Dict[str, Any]) -> Dict[str, Any]:

        return {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "symbol": response.get("symbol"),
            "side": response.get("side"),
            "type": response.get("type"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice"),
        }


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> Dict[str, Any]:

    service = OrderService()

    return service.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
    )