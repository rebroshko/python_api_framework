"""Tests conftest: test data fixtures."""

import pytest


@pytest.fixture
def post_create_payload():
    """Payload for creating a post (from tests/data/posts_create.json)."""
    return load_json("posts_create")


@pytest.fixture
def post_patch_payload():
    """Payload for PATCH post (from tests/data/posts_patch.json)."""
    return load_json("posts_patch")
