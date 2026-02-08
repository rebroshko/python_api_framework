import pytest

from core.api_helper.client import ApiClient
from core.config import load_config
from core.models.post import PostModel
from tests.actions.post import post_create_new_post


@pytest.fixture(scope="session")
def config():
    return load_config()


@pytest.fixture(scope="session")
def api_client(config) -> ApiClient:
    return ApiClient(
        base_uri=config.base_uri,
    )


@pytest.fixture(scope="function")
def create_post_body(api_client: ApiClient) -> PostModel:
    """Фикстура: создаёт тело поста, возвращает PostModel"""
    return PostModel(
        title="E2E test post_models",
        body="post_models created by API",
        userId=1,
    )
