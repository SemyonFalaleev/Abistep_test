from decimal import Decimal
from uuid import UUID
from src.repository.user_repository import UserMemoryRepository
from src.dto.user_dto import UserCreateDTO, UserGetAllDTO, UserGetDTO
from fastapi import HTTPException, status, Response
from src.tools.money_tools import to_cents

class UserService:
    def __init__(self, repo: UserMemoryRepository) -> None:
        self.repo = repo
    
    def create_user(self, data: UserCreateDTO) -> UserGetDTO:
        try:
            user_obj = self.repo.create_user(name=data.name,
                                         email=str(data.email),
                                         balance=data.balance if data.balance is None else Decimal(str(data.balance)))
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="Пользователь с таким email уже создан")
            
        return UserGetDTO.model_validate(user_obj, from_attributes=True)
    
    def transfer_other_user(self, recepient_id: UUID, sender_id: UUID, summ: float) -> Response:
        summ_dec = to_cents(Decimal(str(summ)))
        if recepient_id == sender_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="Нельзя переводить себе")
        try:
            result_writing = self.repo.write_of_from_balance(sender_id, summ_dec)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, 
                                detail="Отправителя с таким id не существует")
        if result_writing is False:
           raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, 
                                detail="Не достаточно средств для перевода")
        try:
            self.repo.credit_to_balance(recepient_id, summ_dec)
        except ValueError:
            self.repo.credit_to_balance(sender_id, summ_dec)
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, 
                                detail="Получателя с таким id не существует")
        return Response(content="OK",
                        status_code=status.HTTP_202_ACCEPTED)
    
    def get_all_users(self) -> UserGetAllDTO:
        user_list = self.repo.get_all_users()
        return UserGetAllDTO(count=len(user_list),
                             users = [UserGetDTO.model_validate(x) for x in user_list])
        




    
