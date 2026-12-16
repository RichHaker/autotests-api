from httpx import Response
from typing import TypedDict

from clients.api_client import APIClient
from clients.public_http_builder import get_public_http_client  # Импортируем builderg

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


# Добавляем builder для PublicUsersClient
def get_public_users_client() -> PublicUsersClient:
    """
    Функция создаёт экземпляр PublicUsersClient с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию PublicUsersClient.
    """
    return PublicUsersClient(client=get_public_http_client())