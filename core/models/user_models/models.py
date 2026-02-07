from typing import Optional

from pydantic import BaseModel


class UserModel(BaseModel):
    id: int
    name: str
    email: str
    username: Optional[str] = None
