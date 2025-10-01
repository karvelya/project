from sqlmodel import Session, select
from app.model.profile import Profile
from app.model.teachers import Teachers
from app.model.profile_role import ProfileRole
from app.db.database import engine
from typing import List, Dict, Any


def add_user(email: str, password: str, full_name: str, role_name: str, subjects: str = None) -> Dict[str, str]:
    """
    Добавление нового пользователя (студента или преподавателя)
    """
    try:
        with Session(engine) as session:
            # Проверяем существование пользователя
            existing_user = session.exec(select(Profile).where(Profile.email == email)).first()
            if existing_user:
                return {"message": "Пользователь с указанной почтой существует"}

            # Получаем ID роли
            role = session.exec(select(ProfileRole).where(ProfileRole.name_role == role_name)).first()
            if not role:
                return {"message": "Роль не найдена"}

            # Разбиваем ФИО на составляющие
            name_parts = full_name.split()
            surname = name_parts[0] if len(name_parts) > 0 else ""
            name = name_parts[1] if len(name_parts) > 1 else ""
            patronymic = name_parts[2] if len(name_parts) > 2 else ""

            # Создаем профиль (пока без group_name)
            profile = Profile(
                surname=surname,
                name=name,
                patronymic=patronymic,
                role_id=role.id_role,
                email=email,
                password=password
            )
            session.add(profile)
            session.commit()
            session.refresh(profile)

            # Если это преподаватель, создаем запись в teachers с предметами
            if role_name.lower() == "преподаватель" and subjects:
                teacher = Teachers(
                    profile_id=profile.id_users,
                    subjects=subjects
                )
                session.add(teacher)
                session.commit()

            return {"message": "Пользователь успешно добавлен"}

    except Exception as e:
        return {"message": f"Ошибка при добавлении пользователя: {str(e)}"}


def get_all_users() -> List[Dict[str, Any]]:
    """
    Получение всех пользователей с их ролями
    """
    with Session(engine) as session:
        statement = select(Profile, ProfileRole).join(ProfileRole)
        results = session.exec(statement)

        users = []
        for profile, role in results:
            full_name = f"{profile.surname or ''} {profile.name or ''} {profile.patronymic or ''}".strip()
            users.append({
                "id": profile.id_users,
                "full_name": full_name,
                "role": role.name_role,
                "email": profile.email
            })
        return users


def get_users_by_role(role_name: str) -> List[Dict[str, Any]]:
    """
    Получение пользователей по роли
    """
    with Session(engine) as session:
        statement = select(Profile, ProfileRole).join(ProfileRole).where(ProfileRole.name_role == role_name)
        results = session.exec(statement)

        users = []
        for profile, role in results:
            full_name = f"{profile.surname or ''} {profile.name or ''} {profile.patronymic or ''}".strip()
            users.append({
                "id": profile.id_users,
                "full_name": full_name,
                "role": role.name_role,
                "email": profile.email
            })
        return users


def get_user_by_id(user_id: int) -> Dict[str, Any]:
    """
    Получение пользователя по ID
    """
    with Session(engine) as session:
        profile = session.get(Profile, user_id)
        if profile:
            role = session.get(ProfileRole, profile.role_id)
            teacher = session.exec(select(Teachers).where(Teachers.profile_id == user_id)).first()

            full_name = f"{profile.surname or ''} {profile.name or ''} {profile.patronymic or ''}".strip()
            return {
                "id": profile.id_users,
                "full_name": full_name,
                "role": role.name_role if role else "Неизвестно",
                "email": profile.email,
                "password": profile.password,
                "subjects": teacher.subjects if teacher else None
            }
        return None


def update_user(user_id: int, email: str = None, password: str = None,
                full_name: str = None, role_name: str = None, subjects: str = None) -> Dict[str, str]:
    """
    Обновление данных пользователя
    """
    try:
        with Session(engine) as session:
            profile = session.get(Profile, user_id)
            if not profile:
                return {"message": "Пользователь не найден"}

            # Обновляем основные данные
            if email:
                profile.email = email
            if password:
                profile.password = password
            if full_name:
                name_parts = full_name.split()
                profile.surname = name_parts[0] if len(name_parts) > 0 else ""
                profile.name = name_parts[1] if len(name_parts) > 1 else ""
                profile.patronymic = name_parts[2] if len(name_parts) > 2 else ""

            # Обновляем роль если нужно
            if role_name:
                role = session.exec(select(ProfileRole).where(ProfileRole.name_role == role_name)).first()
                if role:
                    profile.role_id = role.id_role

            session.add(profile)
            session.commit()

            # Обновляем предметы если это преподаватель
            if subjects and role_name and role_name.lower() == "преподаватель":
                teacher = session.exec(select(Teachers).where(Teachers.profile_id == user_id)).first()
                if teacher:
                    teacher.subjects = subjects
                    session.add(teacher)
                else:
                    # Создаем запись преподавателя если ее нет
                    teacher = Teachers(profile_id=user_id, subjects=subjects)
                    session.add(teacher)
                session.commit()

            return {"message": "Данные пользователя обновлены"}

    except Exception as e:
        return {"message": f"Ошибка при обновлении пользователя: {str(e)}"}