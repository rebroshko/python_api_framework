"""Endpoint path constants for JSONPlaceholder"""

# Posts
POSTS = "/posts"
POST_BY_ID = "/posts/{id}"
POST_COMMENTS = "/posts/{id}/comments"

# Users
USERS = "/users"
USER_BY_ID = "/users/{id}"
USER_POSTS = "/users/{id}/posts"
USER_ALBUMS = "/users/{id}/albums"

# Comments (top-level)
COMMENTS = "/comments"


def post_by_id(post_id: int) -> str:
    return POST_BY_ID.format(id=post_id)


def post_comments(post_id: int) -> str:
    return POST_COMMENTS.format(id=post_id)


def user_by_id(user_id: int) -> str:
    return USER_BY_ID.format(id=user_id)


def user_posts(user_id: int) -> str:
    return USER_POSTS.format(id=user_id)


def user_albums(user_id: int) -> str:
    return USER_ALBUMS.format(id=user_id)
