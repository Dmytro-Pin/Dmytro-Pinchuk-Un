from student import Student


class StudentList:
    def __init__(self, students: list[Student] | None = None) -> None:
        self.students: list[Student] = []
        if students is not None:
            for student in students:
                self.students.append(student)
        self.sort_by_surname()

    def add_student(self, student: Student) -> None:
        self.students.append(student)
        self.sort_by_surname()

    def edit_student(self, index: int, name: str | None = None, surname: str | None = None, phone: str | None = None, course: str | None = None,) -> bool:
        if index < 0 or index >= len(self.students):
            return False

        student = self.students[index]
        if name is not None:
            student.name = name.strip()
        if surname is not None:
            student.surname = surname.strip()
        if phone is not None:
            student.phone = phone.strip()
        if course is not None:
            student.course = course.strip()

        self.sort_by_surname()
        return True

    def delete_student(self, index: int) -> bool:
        if index < 0 or index >= len(self.students):
            return False
        self.students.pop(index)
        return True

    def find_indices_by_surname(self, surname: str) -> list[int]:
        target = surname.strip().lower()
        found_indices: list[int] = []
        for idx, student in enumerate(self.students):
            if student.surname.lower() == target:
                found_indices.append(idx)
        return found_indices

    def find_by_surname(self, surname: str) -> int | None:
        matches = self.find_indices_by_surname(surname)
        if not matches:
            return None
        return matches[0]

    def sort_by_surname(self) -> None:
        self.students.sort(key=lambda s: s.surname.lower())

    def format_numbered_list(self) -> str:
        if not self.students:
            return "Список студентів порожній."

        lines: list[str] = []
        for idx, student in enumerate(self.students, start=1):
            line = f"{idx}. {student}"
            lines.append(line)
        return "\n".join(lines)

    def to_dicts(self) -> list[dict[str, str]]:
        result: list[dict[str, str]] = []
        for student in self.students:
            result.append(student.to_dict())
        return result

    @classmethod
    def from_dicts(cls, rows: list[dict[str, str]]) -> "StudentList":
        loaded_students: list[Student] = []
        for row in rows:
            student = Student.from_dict(row)
            loaded_students.append(student)
        return cls(loaded_students)

    def __len__(self) -> int:
        return len(self.students)