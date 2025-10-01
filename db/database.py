from sqlmodel import SQLModel, create_engine
import os
from dotenv import load_dotenv

# Импортируем все модели чтобы они зарегистрировались в SQLModel
from app.model.profile import Profile
from app.model.profile_role import ProfileRole
from app.model.teachers import Teachers
from app.model.subjects import Subjects

load_dotenv()  # Загружаем переменные окружения из .env
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, echo=True)

def init_db():
    print(DATABASE_URL)
    SQLModel.metadata.create_all(engine)

def drop_db():
    """Функция для удаления всех таблиц"""
    SQLModel.metadata.drop_all(engine)