from app.db.database import init_db, drop_db
from app.controller.user_controller import add_user, get_all_users, get_users_by_role, get_user_by_id, update_user
from app.controller.teacher_controller import get_all_teachers


def recreate_tables():
    """Пересоздаем таблицы с новой схемой"""
    print("Пересоздание таблиц...")
    drop_db()
    init_db()
    print("Таблицы пересозданы!")


def main():
    # Пересоздаем таблицы
    recreate_tables()

    print("=== ДОБАВЛЕНИЕ ПОЛЬЗОВАТЕЛЕЙ ===")

    # Добавляем пользователей (пока без group_name)
    users = [
        {"email": "efimenko@college.ru", "password": "pass123", "full_name": "Ефименко О Г",
         "role": "преподаватель", "subjects": "Обществознание/история"},
        {"email": "zhuravlev@college.ru", "password": "pass123", "full_name": "Роман Журавлев",
         "role": "студент"},
        {"email": "saharov@college.ru", "password": "pass123", "full_name": "Егор Сахаров",
         "role": "студент"},
        {"email": "kurochkin@college.ru", "password": "pass123", "full_name": "Тимофей Курочкин",
         "role": "студент"},
        {"email": "teterina@college.ru", "password": "pass123", "full_name": "Тетерина М А",
         "role": "преподаватель", "subjects": "Информатика"},
        {"email": "filimonova@college.ru", "password": "pass123", "full_name": "Милана Филимонова",
         "role": "студент"},
        {"email": "petrovskiy@college.ru", "password": "pass123", "full_name": "Денис Петровский",
         "role": "студент"},
    ]

    for user in users:
        result = add_user(
            email=user["email"],
            password=user["password"],
            full_name=user["full_name"],
            role_name=user["role"],
            subjects=user.get("subjects")
        )
        print(f"{user['full_name']}: {result['message']}")

    print("\n=== СПИСОК ВСЕХ ПОЛЬЗОВАТЕЛЕЙ ===")
    all_users = get_all_users()
    for user in all_users:
        print(f"{user['full_name']} - {user['role']}")

    print("\n=== СПИСОК ПРЕПОДАВАТЕЛЕЙ ===")
    teachers = get_all_teachers()
    for teacher in teachers:
        print(f"{teacher['full_name']}")
        print(f"  {teacher['subjects']}")

    print("\n=== ДЕМОНСТРАЦИЯ РЕДАКТИРОВАНИЯ ===")
    # Получаем первого пользователя
    user = get_user_by_id(1)
    if user:
        print(f"До редактирования: {user['full_name']}, {user['email']}")

        # Редактируем пользователя
        result = update_user(
            user_id=1,
            email="efimenko_new@college.ru",
            password="new_password",
            full_name="Ефименко Олег Геннадьевич"
        )
        print(f"Результат: {result['message']}")

        # Показываем обновленные данные
        updated_user = get_user_by_id(1)
        print(f"После редактирования: {updated_user['full_name']}, {updated_user['email']}")


if __name__ == "__main__":
    main()