def add(x: float, y: float) -> float:
    return x + y


def sub(x: float, y: float) -> float:
    return x - y


def mul(x: float, y: float) -> float:
    return x * y


def div(x: float, y: float) -> float | str:
    if y == 0:
        return "Помилка: ділення на нуль."
    return x / y


def calc_match(x: float, op: str, y: float) -> float | str:
    match op:
        case "+":
            return add(x, y)
        case "-":
            return sub(x, y)
        case "*":
            return mul(x, y)
        case "/":
            return div(x, y)
        case _:
            return f"Невідома операція: '{op}'"


def run_loop_calculator() -> None:
    print("\n--- Калькулятор у циклі (введіть 'exit' для виходу) ---")
    while True:
        first_raw = input("Перше число (або 'exit'): ").strip().lower()
        if first_raw in {"exit", "quit", "q"}:
            print("Вихід із калькулятора.")
            break

        x = float(first_raw)
        op = input("Операція (+, -, *, /): ").strip()
        y = float(input("Друге число: "))
        print("Результат:", calc_match(x, op, y), "\n")


def test_list_methods() -> None:
    print("\n--- Тестування методів списку ---")
    items = [3, 1, 4]
    print("Початковий список:", items)

    items.append(2)
    print("Після append(2):", items)

    items.extend([9, 5])
    print("Після extend([9, 5]):", items)

    items.insert(1, 99)
    print("Після insert(1, 99):", items)

    items.remove(99)
    print("Після remove(99):", items)

    copied = items.copy()
    print("Копія через copy():", copied)

    items.sort()
    print("Після sort():", items)

    items.reverse()
    print("Після reverse():", items)

    copied.clear()
    print("Копія після clear():", copied)


def test_dict_methods() -> None:
    print("\n--- Тестування методів словника ---")
    student = {"name": "Дмитро", "group": "КБ-251"}
    print("Початковий словник:", student)

    student.update({"score": 92, "group": "КБ-251"})
    print("Після update(...):", student)

    print("keys():", list(student.keys()))
    print("values():", list(student.values()))
    print("items():", list(student.items()))

    del student["group"]
    print("Після del student['group']:", student)

    student.clear()
    print("Після clear():", student)


def find_insert_index(sorted_values: list[float], new_value: float) -> int:
    index = 0
    for item in sorted_values:
        if item < new_value:
            index += 1
        else:
            break
    return index


run_loop_calculator()
test_list_methods()
test_dict_methods()

sorted_nums = [10, 20, 30, 40, 50]
target = float(input("\nВведіть число для пошуку позиції вставки у відсортований список: "))
pos = find_insert_index(sorted_nums, target)
print(f"Відсортований список: {sorted_nums}")
print(f"Позиція вставки для {target}: {pos}")