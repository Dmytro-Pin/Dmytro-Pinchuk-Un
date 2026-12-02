from operations import execute_operation, read_number, read_operation


print("--- Модульний калькулятор ---")
try:
    num1 = read_number("Введіть перше число: ")
    operation = read_operation()
    num2 = read_number("Введіть друге число: ")
    result = execute_operation(num1, operation, num2)
    print("Результат:", result)
except ValueError as err:
    print("Помилка вводу:", err)
except ZeroDivisionError as err:
    print("Помилка обчислення:", err)