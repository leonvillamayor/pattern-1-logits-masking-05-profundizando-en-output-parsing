# 1. Pydantic (la más rica: tipos + validación + enums + constraints)
from pydantic import BaseModel, Field
from enum import Enum

class Currency(str, Enum):
    EUR = "EUR"
    USD = "USD"
    GBP = "GBP"

class Invoice(BaseModel):
    purpose: str = Field(..., min_length=3, description="Concepto de la factura")
    amount: float = Field(..., gt=0, description="Importe en la moneda indicada")
    currency: Currency