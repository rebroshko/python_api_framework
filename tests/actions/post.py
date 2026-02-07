"""Фабрики payload для API постов (слой actions)"""


def post_create_payload(
    title: str | None = None,
    body: str | None = None,
    user_id: int | None = None,
) -> dict:
    """Собрать тело запроса для создания поста"""
    return {
        "title": title if title else "E2E test post_models",
        "body": body if body else "post_models created by API",
        "userId": user_id if user_id else 1,
    }


def post_patch_payload(title: str | None = None) -> dict:
    """Собрать тело запроса для PATCH поста"""
    return {
        "title": title if title else "Updated title only",
    }