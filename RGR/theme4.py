def add(x, y):
    return x + y


def sub(x, y):
    return x - y


def mul(x, y):
    return x * y


def div(x, y):
    if y == 0:
        raise ZeroDivisionError("Ділення на нуль неможливе.")
    return x / y


def calculate(x, op, y):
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


print("--- Калькулятор з обробкою винятків (введіть 'exit' для виходу) ---")
while True:
    first_raw = input("Перше число (або 'exit'): ").strip().lower()
    if first_raw in {"exit", "quit", "q"}:
        print("Вихід із програми.")
        break

    try:
        x = float(first_raw)
        op = input("Операція (+, -, *, /): ").strip()
        y = float(input("Друге число: "))
        result = calculate(x, op, y)
        print("Результат:", result, "\n")
    except ValueError:
        print("Помилка: потрібно ввести коректне число.\n")
    except ZeroDivisionError as error:
        print("Помилка:", error, "\n")