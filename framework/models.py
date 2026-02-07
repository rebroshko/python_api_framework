from typing import Optional

from pydantic import BaseModel


class PostModel(BaseModel):
    id: int
    title: str
    body: str
    userId: int


class UserModel(BaseModel):
    id: int
    name: str
    email: str
    username: Optional[str] = None
