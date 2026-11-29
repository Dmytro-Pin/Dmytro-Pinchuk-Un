class Student:
    def __init__(self, name: str, surname: str, phone: str, course: str) -> None:
        self.name = name.strip()
        self.surname = surname.strip()
        self.phone = phone.strip()
        self.course = course.strip()

    def to_dict(self) -> dict[str, str]:
        return {
            "name": self.name,
            "surname": self.surname,
            "phone": self.phone,
            "course": self.course,
        }

    @classmethod
    def from_dict(cls, data: dict[str, str]) -> "Student":
        return cls(
            name=data.get("name", ""),
            surname=data.get("surname", ""),
            phone=data.get("phone", ""),
            course=data.get("course", ""),
        )

    def __str__(self) -> str:
        return (
            f"Surname: {self.surname} | Name: {self.name} | "
            f"Phone: {self.phone} | Course: {self.course}"
        )