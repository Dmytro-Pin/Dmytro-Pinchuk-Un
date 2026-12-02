class Student:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def __str__(self) -> str:
        return f"{self.name} (вік: {self.age})"


students = [
    Student("Олена", 19),
    Student("Андрій", 18),
    Student("Іван", 20),
    Student("Марія", 18),
]

sorted_by_name = sorted(students, key=lambda student: student.name)
sorted_by_age = sorted(students, key=lambda student: student.age)

print("--- Студенти, відсортовані за ім'ям ---")
for student in sorted_by_name:
    print(student)

print("\n--- Студенти, відсортовані за віком ---")
for student in sorted_by_age:
    print(student)