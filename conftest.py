import pytest

from framework.api_client import BaseHttpClient
from framework.config import load_config


@pytest.fixture(scope="session")
def config():
    """Session-scoped configuration from environment."""
    return load_config()


@pytest.fixture(scope="session")
def api_client(config) -> BaseHttpClient:
    """Session-scoped HTTP client for JSONPlaceholder (no auth)."""
    return BaseHttpClient(
        base_uri=config.base_uri,
    )
