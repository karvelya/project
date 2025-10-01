from sqlmodel import Session, select
from app.model.subjects import Subjects
from app.db.database import engine
from typing import List


def get_all_subjects() -> List[Subjects]:
    """Получение всех предметов"""
    with Session(engine) as session:
        return session.exec(select(Subjects)).all()


def add_subject(name: str, description: str = None) -> dict:
    """Добавление нового предмета"""
    try:
        with Session(engine) as session:
            subject = Subjects(name=name, description=description)
            session.add(subject)
            session.commit()
            return {"message": "Предмет добавлен"}
    except Exception as e:
        return {"message": f"Ошибка: {str(e)}"}