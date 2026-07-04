from sqlmodel import SQLModel, Field
from datetime import datetime

class PostBase(SQLModel):
    text: str
    created_date: datetime
    rubrics: str

class Post(PostBase, table=True):
    __tablename__ = "posts"
    
    id: int = Field(primary_key=True)
