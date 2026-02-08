# Posts
POSTS = "/posts"
POST_BY_ID = "/posts/{id}"
POST_COMMENTS = "/posts/{id}/comments"


def post_by_id(post_id: int) -> str:
    return POST_BY_ID.format(id=post_id)


def post_comments(post_id: int) -> str:
    return POST_COMMENTS.format(id=post_id)
