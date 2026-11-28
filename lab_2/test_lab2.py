from Lab2PinchukDmytroKB251 import (
    add_student_record,
    delete_student_by_name,
    find_student_index_by_name,
    load_students_from_csv,
    save_students_to_csv,
    sort_students,
)


def test_add_and_sort_by_surname():
    """Verify that adding records keeps the list sorted by surname."""
    students = []
    add_student_record(students, "Bob", "Zebra", "0631111111", "2")
    add_student_record(students, "Alice", "Adams", "0632222222", "2")

    assert [s["surname"] for s in students] == ["Adams", "Zebra"]


def test_find_and_delete_student():
    """Verify lookup by name and deletion for existing and missing records."""
    students = [
        {"name": "Bob", "surname": "Smith", "phone": "0631111111", "course": "2"},
        {"name": "Emma", "surname": "Brown", "phone": "0632222222", "course": "2"},
    ]

    assert find_student_index_by_name(students, "Emma") == 1
    assert delete_student_by_name(students, "Emma") is True
    assert len(students) == 1
    assert delete_student_by_name(students, "Unknown") is False


def test_save_and_load_csv(tmp_path):
    """Verify writing student records to CSV and reading them back unchanged."""
    # Use pytest's temporary directory so real project files stay untouched
    csv_file = tmp_path / "students.csv"
    students = [
        {"name": "Ivan", "surname": "Koval", "phone": "0633333333", "course": "2"},
    ]

    save_students_to_csv(csv_file, students)
    loaded = load_students_from_csv(csv_file)

    assert loaded == students


def test_sort_students_case_insensitive():
    """Verify that surname sorting ignores letter casing."""
    students = [
        {"name": "A", "surname": "miller", "phone": "1", "course": "2"},
        {"name": "B", "surname": "Brown", "phone": "2", "course": "2"},
    ]

    sort_students(students)

    assert [s["surname"] for s in students] == ["Brown", "miller"]