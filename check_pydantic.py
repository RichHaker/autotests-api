from pydantic_create_user import CreateUserResponseSchema


data = {
    "user": {
        "id": "123",
        "email": "test@example.com",
        "lastName": "Test",
        "firstName": "Test",
        "middleName": "Test",
    }
}

response = CreateUserResponseSchema(**data)
print("Валидация прошла:", response)
print("Как словарь:", response.model_dump())
print("С alias:", response.model_dump(by_alias=True))