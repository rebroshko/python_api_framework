import allure
import pytest

from core.allure.assertions import assert_equal
from core.endpoint.users_endpoints import USERS_LIST
from core.models.post import PostModel
from core.models.user import UserModel
from core.endpoint.post_endpoints import POSTS


@allure.epic("Smoke")
@allure.feature("Логика без авторизации")
@pytest.mark.smoke
class TestCoreWithoutAuth:
    @allure.story("Доступность эндпоинта постов")
    @allure.description("GET /posts проверка структуры сущности пост и количества существующих данных")
    def test_smoke_posts_available(self, api_client):
        with allure.step("Запрос на получение списка постов"):
            data = api_client.get(POSTS, status=200).as_model(PostModel)
            assert_equal(len(data), 100, "количество сгенерированных постов 100")

    @allure.story("Доступность эндпоинта пользователей")
    @allure.description("GET /users проверка структуры сущности юзер и количества существующих данных")
    def test_smoke_users_available(self, api_client):
        with allure.step("Запрос на получение списка юзеров"):
            data = api_client.get(USERS_LIST, status=200).as_model(UserModel)
            assert_equal(len(data), 10, "количество сгенерированных юзеров 10")
