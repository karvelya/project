# app/model/subjects.py
from sqlmodel import SQLModel, Field
from typing import Optional


class Subjects(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(unique=True, max_length=100)
    description: Optional[str] = None
