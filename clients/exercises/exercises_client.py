from httpx import Response
from typing import TypedDict
from clients.api_client import APIClient
from clients.private_http_builder import AuthenticationUserSchema, get_private_http_client


class GetExercisesQueryDict(TypedDict):
    """Описание структуры запроса на получение списка заданий."""
    courseId: str

class CreateExercisesRequestDict(TypedDict):
    """Описание структуры запроса на создание задания."""
    title: str
    courseId: str
    maxScore: int | None
    minScore: int | None
    orderIndex: int
    description: str
    estimatedTime: str | None

class UpdateExercisesRequestDict(TypedDict):
    """Описание структуры запроса на обновление задания."""
    title: str | None
    maxScore: int | None
    minScore: int | None
    orderIndex: int | None
    description: str | None
    estimatedTime: str | None

class Exercise(TypedDict):
    """Структура задания."""
    id: str
    title: str
    courseId: str
    maxScore: int | None
    minScore: int | None
    orderIndex: int
    description: str
    estimatedTime: str | None

class GetExerciseResponseDict(TypedDict):
    """Структура ответа на получение задания."""
    exercise: Exercise

class GetExercisesResponseDict(TypedDict):
    """Структура ответа на получение списка заданий."""
    exercises: list[Exercise]

class CreateExerciseResponseDict(TypedDict):
    """Структура ответа на создание задания."""
    exercise: Exercise

class UpdateExerciseResponseDict(TypedDict):
    """Структура ответа на обновление задания."""
    exercise: Exercise


class ExercisesClient(APIClient):
    """Клиент для работы с /api/v1/exercises"""
    def get_exercises_api(self, query: GetExercisesQueryDict) -> Response:
        """Метод получения списка заданий."""
        return self.get("/api/v1/exercises", params=query)

    def get_exercise_api(self, exercise_id: str) -> Response:
        """Метод получения задания."""
        return self.get(f"/api/v1/exercises/{exercise_id}")

    def create_exercise_api(self, request: CreateExercisesRequestDict) -> Response:
        """Метод создания задания."""
        return self.post("/api/v1/exercises", json=request)

    def update_exercise_api(self, exercise_id: str, request: UpdateExercisesRequestDict) -> Response:
        """Метод обновления задания."""
        return self.patch(f"/api/v1/exercises/{exercise_id}", json=request)

    def delete_exercise_api(self, exercise_id: str) -> Response:
        """Метод удаления задания."""
        return self.delete(f"/api/v1/exercises/{exercise_id}")

    def get_exercises(self, query: GetExercisesQueryDict) -> GetExercisesResponseDict:
        response = self.get_exercises_api(query)
        return response.json()

    def get_exercise(self, exercise_id: str) -> GetExerciseResponseDict:
        response = self.get_exercise_api(exercise_id)
        return response.json()

    def create_exercise(self, request: CreateExercisesRequestDict) -> CreateExerciseResponseDict:
        response = self.create_exercise_api(request)
        return response.json()

    def update_exercise(self, exercise_id: str, request: UpdateExercisesRequestDict) -> UpdateExerciseResponseDict:
        response = self.update_exercise_api(exercise_id, request)
        return response.json()

def get_exercises_client(user: AuthenticationUserSchema) -> ExercisesClient:
    """
    Функция создаёт экземпляр ExercisesClient с настроенным HTTP-клиентом.

    :param user: Данные пользователя для авторизации.
    :return: Готовый к использованию ExercisesClient.
    """
    return ExercisesClient(client=get_private_http_client(user))