from pydantic import BaseModel
from datetime import datetime

class PostPublic(BaseModel):
    id: int
    text: str
    created_date: datetime
    rubrics: str

class Message(BaseModel):
    status: str
    message: str | None = None
