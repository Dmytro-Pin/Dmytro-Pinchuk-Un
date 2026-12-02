from functions import add, div, mul, sub


def read_number(prompt: str) -> float:
    return float(input(prompt).replace(",", "."))


def read_operation() -> str:
    return input("Введіть операцію (+, -, *, /): ").strip()


def execute_operation(a: float, op: str, b: float) -> float:
    match op:
        case "+":
            return add(a, b)
        case "-":
            return sub(a, b)
        case "*":
            return mul(a, b)
        case "/":
            return div(a, b)
        case _:
            raise ValueError(f"Невідома операція: '{op}'")