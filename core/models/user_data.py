from pydantic.v1 import BaseModel


class UserModel(BaseModel):
    id: int
    name: str
    email: str
    username: str | None = None
