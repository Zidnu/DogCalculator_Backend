from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

import dtos.users
from custom_exceptions.conflict_exception import ConflictException
from factories.services import user_service_factory
from services.abc_user_service import ABCUserService

router = APIRouter(prefix='/api/users', tags=['users'])

UserServ = Annotated[ABCUserService, Depends(user_service_factory)]

@router.post('/register', status_code=status.HTTP_201_CREATED)
def register(request_data: dtos.users.CreateUserReq,
             _user_service: UserServ) -> dtos.users.UserDto:
    try:
        return _user_service.register(request_data.username, request_data.password)
    except ConflictException as error:
        raise HTTPException(status_code=409, detail=str(error))