from sqlmodel import SQLModel, Field
from typing import Optional


class Teachers(SQLModel, table=True):
    __tablename__ = "teachers"

    id: Optional[int] = Field(default=None, primary_key=True)
    profile_id: int = Field(foreign_key="profile.id_users")
    subjects: str  # Добавляем поле для предметов
    department: Optional[str] = None
    academic_degree: Optional[str] = None