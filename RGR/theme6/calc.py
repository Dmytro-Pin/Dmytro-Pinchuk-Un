from operations import execute_operation, read_number, read_operation, write_log


print("--- Модульний калькулятор з логуванням ---")
num1 = None
operation = None
num2 = None

try:
    num1 = read_number("Введіть перше число: ")
    operation = read_operation()
    num2 = read_number("Введіть друге число: ")
    result = execute_operation(num1, operation, num2)
    print("Результат:", result)
    print("Запис додано до calc.log")
except ValueError as err:
    write_log(f"inputs: a={num1}, b={num2} | op={operation} | result=ValueError ({err})")
    print("Помилка вводу:", err)
except ZeroDivisionError as err:
    write_log(f"inputs: a={num1}, b={num2} | op={operation} | result=ZeroDivisionError ({err})")
    print("Помилка обчислення:", err)