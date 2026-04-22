import math

class CalculatorCore:
    def add(self, x, y): return x + y
    def subtract(self, x, y): return x - y
    def multiply(self, x, y): return x * y

    def divide(self, x, y):
        if y == 0:
            raise ValueError("Divisão por zero")
        return x / y

    def power(self, x, y): return x ** y

    def sqrt(self, x):
        if x < 0:
            raise ValueError("Raiz inválida")
        return math.sqrt(x)

    def sin(self, x): return math.sin(math.radians(x))
    def cos(self, x): return math.cos(math.radians(x))
    def tan(self, x): return math.tan(math.radians(x))

    def log(self, x): return math.log10(x)
    def ln(self, x): return math.log(x)

    def pi(self): return math.pi
    def e(self): return math.e