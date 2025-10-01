from app.model.profile_role import ProfileRole
from sqlmodel import Session
import psycopg2
from app.db.database import engine


def add_role(data: ProfileRole) -> str:
    """
        Добавление данных в профиль
        :return: сообщение о выполнении операции
        """
    try:
        with Session(engine) as session:
            session.add(data)
            session.commit()
            return {"message": "Добавление выполнено"}
    except psycopg2.Error:
        session.rollback()
        return {"message": "Добавление не выполнено"}
