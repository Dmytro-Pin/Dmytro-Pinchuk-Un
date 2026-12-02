students = [
    {"name": "Олена", "score": 88},
    {"name": "Андрій", "score": 95},
    {"name": "Іван", "score": 76},
    {"name": "Марія", "score": 91},
]

by_name = sorted(students, key=lambda item: item["name"])
by_score_asc = sorted(students, key=lambda item: item["score"])
by_score_desc = sorted(students, key=lambda item: item["score"], reverse=True)

print("Початковий список:", students)
print("\nСортування за ім'ям (lambda item: item['name']):")
for person in by_name:
    print(f"  {person['name']}: {person['score']}")

print("\nСортування за оцінкою за зростанням:")
for person in by_score_asc:
    print(f"  {person['name']}: {person['score']}")

print("\nСортування за оцінкою за спаданням:")
for person in by_score_desc:
    print(f"  {person['name']}: {person['score']}")