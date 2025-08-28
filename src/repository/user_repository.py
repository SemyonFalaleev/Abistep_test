
from decimal import Decimal
import threading
from typing import Dict, List
from src.tools.money_tools import to_cents
from src.db.models import UserRecord
from uuid import UUID, uuid4


class UserMemoryRepository():
    """
    Иммитация релаьного репозитория
    """
    def __init__(self) -> None:
        self._users_by_id: Dict[UUID, UserRecord] = {}
        self._id_by_email: Dict[str, UUID] = {}
        self._lock = threading.RLock()
        
    def list_users(self) -> List[UserRecord]:
        with self._lock:
            return list(self._users_by_id.values())

    def get_by_id(self, user_id: UUID) -> UserRecord | None:
        with self._lock:
            return self._users_by_id.get(user_id)

    def has_email(self, email: str) -> bool:
        with self._lock:
            return email in self._id_by_email

    def create_user(self, name: str, email: str, balance: Decimal | None = None) -> UserRecord:
        balance = to_cents(balance if balance is not None else Decimal("0"))
        with self._lock:
            if email in self._id_by_email:
                raise ValueError("email_not_unique")
            uuid = uuid4()
            rec = UserRecord(id=uuid, name=name, email=email, balance=balance)
            self._users_by_id[uuid] = rec
            self._id_by_email[email] = uuid
            return rec
        
    def get_all_users(self) -> List[UserRecord]:
        return [user for user in self._users_by_id.values()]
        
    def write_of_from_balance(self, id: UUID, summ: Decimal) -> bool:
        with self._lock:
            if not id in self._users_by_id:
                raise ValueError("user_not_found")
            current_balance = self._users_by_id[id].balance
            if current_balance - summ >= Decimal("0"):
                self._users_by_id[id].balance =  current_balance - summ
                return True
            else:
                return False
    
    def credit_to_balance(self, id: UUID, summ: Decimal) -> None:
        with self._lock:
            if not id in self._users_by_id:
                raise ValueError("user_not_found")
            current_balance = self._users_by_id[id].balance
            self._users_by_id[id].balance = current_balance + summ



        
# Создаю экземпляр внутри модуля, чтобы состояние сохранялось между вызовами  
# Условный синглтон      
user_repository = UserMemoryRepository() 
