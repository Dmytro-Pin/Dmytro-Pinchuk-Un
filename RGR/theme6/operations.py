from datetime import datetime
from pathlib import Path
from functions import add, div, mul, sub

LOG_FILE = Path(__file__).resolve().parent / "calc.log"


def write_log(message: str) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as log_file:
        log_file.write(f"[{timestamp}] {message}\n")


def read_number(prompt: str) -> float:
    return float(input(prompt).replace(",", "."))


def read_operation() -> str:
    return input("Введіть операцію (+, -, *, /): ").strip()


def execute_operation(a: float, op: str, b: float) -> float:
    match op:
        case "+":
            result = add(a, b)
        case "-":
            result = sub(a, b)
        case "*":
            result = mul(a, b)
        case "/":
            result = div(a, b)
        case _:
            error_msg = f"Невідома операція: '{op}'"
            write_log(f"inputs: a={a}, b={b} | op={op} | result=ERROR ({error_msg})")
            raise ValueError(error_msg)

    write_log(f"inputs: a={a}, b={b} | op={op} | result={result}")
    return result