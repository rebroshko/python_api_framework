import pytest

from core.api_helper.client import ApiClient
from core.config import load_config


@pytest.fixture(scope="session")
def config():
    """Session-scoped configuration from environment."""
    return load_config()


@pytest.fixture(scope="session")
def api_client(config) -> ApiClient:
    """Session-scoped HTTP client for JSONPlaceholder (no auth)."""
    return ApiClient(
        base_uri=config.base_uri,
    )
