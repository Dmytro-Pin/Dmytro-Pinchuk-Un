import math

def discriminant(a: float, b: float, c: float) -> float:
    """Calculate the discriminant"""
    return b**2 - 4 * a * c

def solve_quadratic(a, b, c):
    if a == 0:
        if b == 0:
            if c != 0:
                return "Рівняння не має розв'язків (0 = c)."
            return "Безліч розв'язків (0 = 0)."
        x = -c / b
        return f"Лінійний випадок (a = 0): x = {x}"

    d = discriminant(a, b, c)
    if d > 0:
        sqrt_d = math.sqrt(d)
        x1 = (-b - sqrt_d) / (2 * a)
        x2 = (-b + sqrt_d) / (2 * a)
        return f"D = {d} > 0, два корені: x1 = {x1}, x2 = {x2}"
    elif d == 0:
        x = -b / (2 * a)
        return f"D = 0, один корінь: x = {x}"
    else:
        return f"D = {d} < 0, дійсних коренів немає."


def add(x, y):
    return x + y


def sub(x, y):
    return x - y


def mul(x, y):
    return x * y


def div(x, y):
    if y == 0:
        return "Помилка: ділення на нуль."
    return x / y


def calc_if_else(x, op, y):
    if op == "+":
        return add(x, y)
    elif op == "-":
        return sub(x, y)
    elif op == "*":
        return mul(x, y)
    elif op == "/":
        return div(x, y)
    else:
        return f"Невідома операція: '{op}'"


def calc_match(x, op, y):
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


print("--- Квадратне рівняння ---")
a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
c = float(input("Введіть c: "))
print(solve_quadratic(a, b, c))

print("\n--- Калькулятор (if / else) ---")
x1 = float(input("Перше число: "))
op1 = input("Операція (+, -, *, /): ").strip()
y1 = float(input("Друге число: "))
print("Результат (if/else):", calc_if_else(x1, op1, y1))

print("\n--- Калькулятор (match / case) ---")
x2 = float(input("Перше число: "))
op2 = input("Операція (+, -, *, /): ").strip()
y2 = float(input("Друге число: "))
print("Результат (match/case):", calc_match(x2, op2, y2))