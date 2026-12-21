from httpx import Response

from clients.api_client import APIClient
from clients.public_http_builder import get_public_http_client  # Импортируем builderg
from clients.users.users_schema import CreateUserRequestSchema, CreateUserResponseSchema



class PublicUsersClient(APIClient):
    """Клиент для публичных методов API пользователей."""
    def create_user_api(self, request: CreateUserRequestSchema) -> Response:
        return self.post("/api/v1/users", json=request.model_dump(by_alias=True))

    def create_user(self, request: CreateUserRequestSchema) -> CreateUserResponseSchema:
        response = self.create_user_api(request)
        return CreateUserResponseSchema.model_validate_json(response.text)


# Добавляем builder для PublicUsersClient
def get_public_users_client() -> PublicUsersClient:
    """
    Функция создаёт экземпляр PublicUsersClient с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию PublicUsersClient.
    """
    return PublicUsersClient(client=get_public_http_client())