import csv
from pathlib import Path

from studentlist import StudentList


class FileManager:
    FIELDNAMES = ["name", "surname", "phone", "course"]

    def __init__(self, filepath: str | Path) -> None:
        self.filepath = Path(filepath)

    def load_students(self) -> StudentList:
        if not self.filepath.exists():
            return StudentList()

        rows: list[dict[str, str]] = []
        with self.filepath.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                clean_row: dict[str, str] = {}
                for field in self.FIELDNAMES:
                    value = row.get(field, "")
                    clean_row[field] = value if value is not None else ""
                rows.append(clean_row)

        return StudentList.from_dicts(rows)

    def save_students(self, student_list: StudentList) -> None:
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        rows = student_list.to_dicts()

        with self.filepath.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=self.FIELDNAMES)
            writer.writeheader()
            for row in rows:
                writer.writerow(row)