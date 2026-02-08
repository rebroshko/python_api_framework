import random

import allure
import pytest

from core import ApiClient
from core.allure.assertions import assert_equal
from core.models.comment import CommentModel
from core.models.post import PostModel
from core.endpoint.post_endpoints import (
    POSTS,
    post_by_id,
    post_comments,
)
from tests.actions.post import delete_post, post_create_new_post


@allure.epic("E2E")
@allure.feature("Посты")
@pytest.mark.e2e
class TestPostsE2E:
    @allure.story("Чтение контента: навигация от списка к деталям")
    @allure.description("Пользователь просматривает ленту, выбирает пост и проверяет его комментарии")
    def test_e2e_posts_list_then_post_then_comments(self, api_client: ApiClient):
        with allure.step("Запрос на получение списка постов"):
            posts = api_client.get(POSTS, status=200).as_model(PostModel)
            assert_equal(len(posts), 100, "количество постов 100")

        with allure.step("Запрос на получение данных поста по рандомному посту из posts"):
            random_post_id = random.choice(posts).id
            post = api_client.get(post_by_id(random_post_id), status=200).as_model(PostModel)
            assert_equal(post.id, random_post_id, "id поста совпадает")

        with allure.step("Запрос на получение комментариев по рандомному посту"):
            comments_list = api_client.get(post_comments(random_post_id), status=200).as_model(CommentModel)

        for i in comments_list:
            assert_equal(i.postId, random_post_id, "все комментарии принадлежат нашему посту")

    @allure.story("Управление контентом: создание и редактирование постов")
    @allure.description("Полный цикл создания, редактирования и удаления поста через API")
    def test_crud_post_create_and_patch_update(self, api_client: ApiClient, create_post_body: PostModel):
        with allure.step("Запрос на создание поста"):
            new_post = post_create_new_post(api_client=api_client, post_body=create_post_body)

        assert_equal(
            new_post.dict(exclude={"id"}),
            create_post_body.dict(exclude={"id"}),
            "данные созданного поста те же что были при создании"
        )

        patch_body = PostModel(
            title="E2E patch",
            body="CRUD updated body",
        )
        with allure.step("Запрос на редактирование поста"):
            edit_post = api_client.patch(post_by_id(new_post.id), status=200, json_body=patch_body).as_model(PostModel)

        assert_equal(edit_post.title, patch_body.title, "title измененного поста соответствует редактированному")
        assert_equal(edit_post.body, patch_body.body, "body измененного поста соответствует редактированному")

        with allure.step("Запрос на удаление поста"):
            delete_post(api_client, post_id=new_post.id)
