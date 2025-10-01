from typing import Optional
from sqlmodel import SQLModel, Field


class ProfileRole(SQLModel, table=True):
    id_role: int = Field(default=None, primary_key=True)
    name_role: str = Field(max_length=30)
