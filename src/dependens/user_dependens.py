from fastapi import Depends
from src.services.user_service import UserService
from src.repository.user_repository import user_repository

def get_user_repository():
    return user_repository

def get_user_service(repo=Depends(get_user_repository)):
    return UserService(repo)