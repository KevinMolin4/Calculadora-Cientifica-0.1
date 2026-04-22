from calculator_core import CalculatorCore
import math

class CalculatorEngine:
    def __init__(self):
        self.core = CalculatorCore()

    def evaluate(self, expression):
        allowed = {
            "sin": self.core.sin,
            "cos": self.core.cos,
            "tan": self.core.tan,
            "sqrt": self.core.sqrt,
            "log": self.core.log,
            "ln": self.core.ln,
            "pi": self.core.pi(),
            "e": self.core.e(),
            "pow": pow,
            "abs": abs
        }

        try:
            return eval(expression, {"__builtins__": {}}, allowed)
        except Exception:
            return "Erro"