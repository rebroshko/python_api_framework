from pydantic.v1 import BaseModel, Extra


class PostModel(BaseModel):
    id: int | None
    title: str
    body: str
    userId: int | None

    class Config:
        extra = Extra.allow
        exclude_none = True
