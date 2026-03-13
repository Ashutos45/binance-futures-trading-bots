import re
from typing import Optional
from pydantic import BaseModel, Field, field_validator
VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


class OrderInput(BaseModel):
    symbol: str = Field(..., min_length=5, max_length=20)
    side: str
    order_type: str
    quantity: float
    price: Optional[float] = None

    @field_validator("symbol")
    @classmethod
    def validate_symbol(cls, value: str) -> str:
        value = value.upper()

        if not re.match(r"^[A-Z0-9]{5,20}$", value):
            raise ValueError("Invalid symbol format")

        return value

    @field_validator("side")
    @classmethod
    def validate_side(cls, value: str) -> str:
        value = value.upper()

        if value not in VALID_SIDES:
            raise ValueError("Side must be BUY or SELL")

        return value

    @field_validator("order_type")
    @classmethod
    def validate_order_type(cls, value: str) -> str:
        value = value.upper()

        if value not in VALID_ORDER_TYPES:
            raise ValueError("Order type must be MARKET or LIMIT")

        return value

    @field_validator("quantity")
    @classmethod
    def validate_quantity(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("Quantity must be greater than zero")

        return round(value, 8)

    @field_validator("price")
    @classmethod
    def validate_price(cls, value: Optional[float]) -> Optional[float]:
        if value is None:
            return value

        if value <= 0:
            raise ValueError("Price must be greater than zero")

        return round(value, 8)


def validate_order_input(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> OrderInput:

    order = OrderInput(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
    )

    if order.order_type == "LIMIT" and order.price is None:
        raise ValueError("LIMIT orders require a price")

    return order