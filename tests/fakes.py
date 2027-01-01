import models
from services.abc_user_service import ABCUserService


class FakeUserService(ABCUserService):
    def __init__(self, user: models.User = None, raises: Exception | None = None):
        self._user = user
        self._raises = raises

    def register(self, username: str, password: str) -> models.User:
        if self._raises:
            raise self._raises
        return self._user

    def get_user_by_username(self, username: str) -> models.User | None:
        return self._user