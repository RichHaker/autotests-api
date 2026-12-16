from httpx import Response
from typing import TypedDict
from clients.api_client import APIClient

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