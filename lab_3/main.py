from pathlib import Path

from filemanager import FileManager
from student import Student
from studentlist import StudentList


def print_menu() -> None:
    print("\n--- Телефонний довідник студентів ---")
    print("1. Показати список студентів")
    print("2. Додати нового студента")
    print("3. Редагувати дані студента")
    print("4. Видалити студента")
    print("5. Знайти студента за прізвищем")
    print("6. Зберегти та вийти")


def ask_index(group: StudentList, action_name: str) -> int | None:
    if len(group) == 0:
        print("Список студентів порожній.")
        return None

    print(group.format_numbered_list())
    raw_value = input(f"Введіть номер студента для {action_name}: ").strip()
    if not raw_value.isdigit():
        print("Помилка: потрібно ввести ціле число.")
        return None

    index = int(raw_value) - 1
    if index < 0 or index >= len(group):
        print("Помилка: студента з таким номером немає у списку.")
        return None

    return index


def handle_add(group: StudentList) -> None:
    name = input("Ім'я: ").strip()
    surname = input("Прізвище: ").strip()
    phone = input("Телефон: ").strip()
    course = input("Курс: ").strip()

    if not name or not surname:
        print("Помилка: ім'я та прізвище не можуть бути порожніми.")
        return

    student = Student(name=name, surname=surname, phone=phone, course=course)
    group.add_student(student)
    print("Студента додано.")


def handle_edit(group: StudentList) -> None:
    index = ask_index(group, "редагування")
    if index is None:
        return

    current = group.students[index]
    print("Залиште поле порожнім, якщо не хочете його змінювати.")

    new_name = input(f"Нове ім'я [{current.name}]: ").strip()
    new_surname = input(f"Нове прізвище [{current.surname}]: ").strip()
    new_phone = input(f"Новий телефон [{current.phone}]: ").strip()
    new_course = input(f"Новий курс [{current.course}]: ").strip()

    group.edit_student(
        index=index,
        name=new_name if new_name else None,
        surname=new_surname if new_surname else None,
        phone=new_phone if new_phone else None,
        course=new_course if new_course else None,
    )
    print("Дані студента оновлено.")


def handle_delete(group: StudentList) -> None:
    index = ask_index(group, "видалення")
    if index is None:
        return

    deleted_student = group.students[index]
    group.delete_student(index)
    print(f"Видалено: {deleted_student.surname} {deleted_student.name}")


def handle_search(group: StudentList) -> None:
    surname = input("Введіть прізвище для пошуку: ").strip()
    if not surname:
        print("Прізвище не введено.")
        return

    indices = group.find_indices_by_surname(surname)
    if not indices:
        print("Студентів із таким прізвищем не знайдено.")
        return

    print("Знайдені записи:")
    for idx in indices:
        print(f"{idx + 1}. {group.students[idx]}")


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    csv_path = base_dir / "students.csv"

    storage = FileManager(csv_path)
    group = storage.load_students()
    print(f"Завантажено записів: {len(group)}")

    while True:
        print_menu()
        choice = input("Оберіть дію (1-6): ").strip()

        if choice == "1":
            print("\n" + group.format_numbered_list())
        elif choice == "2":
            handle_add(group)
        elif choice == "3":
            handle_edit(group)
        elif choice == "4":
            handle_delete(group)
        elif choice == "5":
            handle_search(group)
        elif choice == "6":
            storage.save_students(group)
            print(f"Дані збережено у {csv_path.name}. Вихід із програми.")
            break
        else:
            print("Невірний вибір. Введіть цифру від 1 до 6.")


if __name__ == "__main__":
    main()