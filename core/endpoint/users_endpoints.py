# Users
USERS_LIST = "/users"
USER_BY_ID = "/users/{id}"
USER_POSTS = "/users/{id}/posts"
USER_ALBUMS = "/users/{id}/albums"


def user_by_id(user_id: int) -> str:
    return USER_BY_ID.format(id=user_id)


def user_posts(user_id: int) -> str:
    return USER_POSTS.format(id=user_id)


def user_albums(user_id: int) -> str:
    return USER_ALBUMS.format(id=user_id)
