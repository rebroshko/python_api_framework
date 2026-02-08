import allure

from core import ApiClient
from core.api_helper.response import ApiResponse
from core.decorators.allure_step import allure_step_template
from core.models.post import PostModel
from tests.actions.json_placeholder_endpoints import POSTS, post_by_id


@allure.step("Запрос на создание поста")
def post_create_new_post(
        api_client: ApiClient,
        title: str | None = None,
        body: str | None = None,
        user_id: int | None = None,
) -> ApiResponse:
    body = PostModel(
        title=title if title else "E2E test post_models",
        body=body if body else "post_models created by API",
        userId=user_id if user_id else 1,
    )
    return api_client.post(POSTS, status=201, json_body=body)


@allure.step("Запрос на удаление поста")
def delete_post(api_client: ApiClient, post_id: int) -> ApiResponse:
    return api_client.delete(post_by_id(post_id), status=200)
