from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field

class Profile(SQLModel, table=True):
    __tablename__ = "profile"

    id_users: Optional[int] = Field(default=None, primary_key=True)
    surname: Optional[str] = None
    name: Optional[str] = None
    patronymic: Optional[str] = None
    role_id: int = Field(foreign_key="profilerole.id_role")
    email: str = Field(max_length=30, unique=True)
    password: str = Field(max_length=30)
    group_name: Optional[str] = None  # Добавляем поле для группы
    created_at: datetime = Field(default_factory=datetime.now)