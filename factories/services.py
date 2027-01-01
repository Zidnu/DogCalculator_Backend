from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from db import get_db
from services.user_service import UserService

OpenSaSession = Annotated[Session, Depends(get_db)]

def user_service_factory(_repository: OpenSaSession) -> UserService:
    return UserService(_repository)