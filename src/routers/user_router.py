from uuid import UUID
from fastapi import APIRouter, Response, status, Depends
from src.dto.user_dto import UserGetDTO, UserCreateDTO, UserGetAllDTO
from src.dependens.user_dependens import get_user_service
from src.services.user_service import UserService

router = APIRouter(tags=["User"])


@router.post(
    "/users",
    status_code=status.HTTP_201_CREATED,
    response_model=UserGetDTO
)
def create_user(data: UserCreateDTO, service: UserService=Depends(get_user_service)) -> UserGetDTO:
    return service.create_user(data)
    
@router.post(
    "/transfer",
    status_code=status.HTTP_201_CREATED,
    response_model=None
)
def transfer_other_user(from_user_id: UUID, to_user_id: UUID, amount: float,
                        service: UserService=Depends(get_user_service)) -> Response:
    return service.transfer_other_user(to_user_id, from_user_id, amount)

@router.get(
    "/users",
    status_code=status.HTTP_200_OK,
    response_model=UserGetAllDTO
)
def get_all_users(service: UserService=Depends(get_user_service)) -> UserGetAllDTO:
    return service.get_all_users()