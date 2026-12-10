import tkinter as tk
from tkinter import messagebox
def calculate():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        op = operator.get().strip()
        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                raise ZeroDivisionError
            result = a / b
        else:
            raise ValueError
        result_label.config(text=f"result: {result}")
    except ZeroDivisionError:
        messagebox.showerror("Error", "Cannot divide by zero")
    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers and operator.")
root = tk.Tk()
root.title("Calculator")
tk.Label(root, text = "First Number").grid(row=0, column=0)
entry_a = tk.Entry(root)
entry_a.grid(row=0, column=1)
tk.Label(root , text = "Operator (+  -  *  /)").grid(row=1, column=0)
operator = tk.Entry(root)
operator.grid(row=1, column=1)
tk.Label(root, text = "Second Number").grid(row=2, column=0)
entry_b = tk.Entry(root)
entry_b.grid(row=2, column=1)
tk.Button(root, text="Calculate", command=calculate).grid(row=3, column=0, columnspan=2)
result_label = tk.Label(root, text="Result:")
result_label.grid(row=4, column=0, columnspan=2)
root.mainloop()