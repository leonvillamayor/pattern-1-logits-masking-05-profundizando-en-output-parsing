# 2. dataclass (nativa de Python, sin dependencias; sin validación automática)
from dataclasses import dataclass
from enum import Enum

class Currency(str, Enum):
    EUR, USD, GBP = "EUR", "USD", "GBP"

@dataclass
class Invoice:
    purpose: str
    amount: float
    currency: Currency