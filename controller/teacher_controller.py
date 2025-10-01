from sqlmodel import Session, select
from app.model.teachers import Teachers
from app.model.profile import Profile
from app.db.database import engine
from typing import List, Dict, Any


def get_all_teachers() -> List[Dict[str, Any]]:
    """
    Получение списка всех преподавателей с их предметами
    """
    with Session(engine) as session:
        statement = select(Teachers, Profile).join(Profile)
        results = session.exec(statement)

        teachers = []
        for teacher, profile in results:
            full_name = f"{profile.surname or ''} {profile.name or ''} {profile.patronymic or ''}".strip()
            teachers.append({
                "id": teacher.id,
                "full_name": full_name,
                "subjects": teacher.subjects,
                "email": profile.email
            })
        return teachers


def update_teacher_subjects(teacher_id: int, subjects: str) -> Dict[str, str]:
    """
    Обновление предметов преподавателя
    """
    try:
        with Session(engine) as session:
            teacher = session.get(Teachers, teacher_id)
            if teacher:
                teacher.subjects = subjects
                session.add(teacher)
                session.commit()
                return {"message": "Предметы обновлены"}
            return {"message": "Преподаватель не найден"}
    except Exception as e:
        return {"message": f"Ошибка: {str(e)}"}