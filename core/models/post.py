from pydantic.v1 import BaseModel


class PostModel(BaseModel):
    id: int | None
    title: str | None
    body: str | None
    userId: int | None
