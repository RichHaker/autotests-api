from httpx import Response
from typing import TypedDict

from clients.api_client import APIClient

class CreateUserRequest(TypedDict):
    """Структура запроса на создание пользователя."""
    email: str
    password: str
    lastName: str
    firstName: str
    middleName: str


class PublicUsersClient(APIClient):
    """Клиент для публичных методов API пользователей."""
    def create_user_api(self, request: CreateUserRequest) -> Response:
        return self.post("/api/v1/users", json=request)