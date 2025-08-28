# Условная модель, как и было сказанно в задании, без использования орм, миграций, бд
from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID

@dataclass
class UserRecord:
    id: UUID
    name: str
    email: str
    balance: Decimal

