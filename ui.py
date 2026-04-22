import tkinter as tk
import os
from calculator_engine import CalculatorEngine


class CalculatorUI:
    def __init__(self):
        self.engine = CalculatorEngine()

        self.janela = tk.Tk()
        self.janela.title("Calculadora Científica")
        self.janela.geometry("320x420")

        # Ícone (caminho seguro)
        caminho_icone = os.path.join(os.path.dirname(__file__), "logo.ico")
        self.janela.iconbitmap(caminho_icone)

        self.entry = tk.Entry(self.janela, font=("Arial", 18), justify="right")
        self.entry.grid(row=0, column=0, columnspan=4, sticky="nsew", pady=10)

        self.create_buttons()

        # CONFIGURAÇÃO DO GRID (CORREÇÃO PRINCIPAL)
        for i in range(6):
            self.janela.grid_rowconfigure(i, weight=1)

        for i in range(4):
            self.janela.grid_columnconfigure(i, weight=1)

    def click(self, value):
        if value == "=":
            result = self.engine.evaluate(self.entry.get())
            self.entry.delete(0, tk.END)
            self.entry.insert(0, str(result))

        elif value == "C":
            self.entry.delete(0, tk.END)

        else:
            self.entry.insert(tk.END, value)

    def create_buttons(self):
        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+",
            "sqrt(", "sin(", "cos(", "tan("
        ]

        for i, b in enumerate(buttons):
            tk.Button(
                self.janela,
                text=b,
                font=("Arial", 12),
                command=lambda v=b: self.click(v)
            ).grid(
                row=(i // 4) + 1,
                column=i % 4,
                sticky="nsew",
                padx=5,
                pady=5
            )

    def run(self):
        self.janela.mainloop()