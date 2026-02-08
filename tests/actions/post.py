from core import ApiClient
from core.api_helper.response import ApiResponse
from core.decorators.allure_step import allure_step_template
from core.models.post import PostModel
from tests.actions.endpoints import POSTS_LIST, post_by_id


@allure_step_template("Запрос на создание поста")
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
    return api_client.post(POSTS_LIST, json_body=body, expected_status=201)


@allure_step_template("Запрос на редактирование поста")
def patch_edit_post(
        api_client: ApiClient,
        post_id: int,
        title: str | None = None,
) -> ApiResponse:
    body = PostModel(
        title=title if title else "Updated title only",
    )
    return api_client.patch(post_by_id(post_id), json_body=body, expected_status=200)
