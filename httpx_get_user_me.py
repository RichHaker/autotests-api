import httpx

login_payload = {
    "email": "monte@example.com",
    "password": "Monte83)"
}

# Выполняем запрос на аутентификацию
login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_payload)
access_token = login_response.json()["token"]["accessToken"]


headers = {
    "Authorization": f"Bearer {access_token}"
}

# Выполняем запрос на обновление токена
me_response = httpx.get("http://localhost:8000/api/v1/users/me", headers=headers)

print("User data:", me_response.json())
print("Status Code:", me_response.status_code)