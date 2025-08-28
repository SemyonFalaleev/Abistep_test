from uuid import UUID
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from decimal import Decimal

class UserBaseDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class UserCreateDTO(UserBaseDTO):
    name: str = Field(min_length=1, max_length=200)
    email: EmailStr
    balance: Decimal | None = None

class UserGetDTO(UserBaseDTO):
    id: UUID
    name: str
    email: EmailStr
    balance: Decimal

class UserGetAllDTO(UserBaseDTO):
    count: int
    users: list[UserGetDTO]

class TransferRequestDTO(UserBaseDTO):
    from_user_id: UUID
    to_user_id: UUID
    amount: Decimal = Field(gt=None)

class TransferResultDTO(UserBaseDTO):
    from_user_id: UUID
    to_user_id: UUID
    amount: Decimal
    from_balance: Decimal
    to_balance: Decimal