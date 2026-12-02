class Calculator:
    def add(self, a: float, b: float) -> float:
        return a + b

    def sub(self, a: float, b: float) -> float:
        return a - b

    def mul(self, a: float, b: float) -> float:
        return a * b

    def div(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Ділення на нуль неможливе.")
        return a / b

    def calculate(self, op: str, a: float, b: float) -> float:
        match op:
            case "+":
                return self.add(a, b)
            case "-":
                return self.sub(a, b)
            case "*":
                return self.mul(a, b)
            case "/":
                return self.div(a, b)
            case _:
                raise ValueError(f"Невідома операція: '{op}'")