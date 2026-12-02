from calculator_class import Calculator


class CalculatorApp:
    def __init__(self) -> None:
        self.calc = Calculator()

    def run(self) -> None:
        print("--- ООП Калькулятор ---")
        try:
            a = float(input("Введіть перше число: ").replace(",", "."))
            op = input("Введіть операцію (+, -, *, /): ").strip()
            b = float(input("Введіть друге число: ").replace(",", "."))
            result = self.calc.calculate(op, a, b)
            print("Результат:", result)
        except ValueError as err:
            print("Помилка вводу:", err)
        except ZeroDivisionError as err:
            print("Помилка обчислення:", err)