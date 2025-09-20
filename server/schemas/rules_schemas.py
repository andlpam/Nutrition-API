from typing import Any, Annotated
from decimal import Decimal, ROUND_HALF_UP
from pydantic import BeforeValidator, AfterValidator


def transform_float_to_str(value: Any) -> Decimal:
    
    if isinstance(value,float):
        return str(value)
    return value

def round_to_two_decimal_places(value : Decimal) -> Decimal:
    """Always validate a number to two decimal places"""
    return value.quantize(Decimal('0.00'), rounding= ROUND_HALF_UP)

DecimalNumber = Annotated[Decimal, BeforeValidator(transform_float_to_str), AfterValidator(round_to_two_decimal_places)]