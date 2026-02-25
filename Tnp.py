import tkinter as tk
import math

root = tk.Tk()
root.title("Advanced Scientific Calculator")
root.geometry("400x550")
root.resizable(False, False)

expression = ""

# ================= Functions =================
def press(value):
    global expression
    expression += str(value)
    entry_text.set(expression)

def clear():
    global expression
    expression = ""
    entry_text.set("")

def backspace():
    global expression
    expression = expression[:-1]
    entry_text.set(expression)

def calculate():
    global expression
    try:
        result = str(eval(expression))
        entry_text.set(result)
        expression = result
    except:
        entry_text.set("Error")
        expression = ""

def sin():
    global expression
    expression = str(math.sin(math.radians(float(expression))))
    entry_text.set(expression)

def cos():
    global expression
    expression = str(math.cos(math.radians(float(expression))))
    entry_text.set(expression)

def tan():
    global expression
    expression = str(math.tan(math.radians(float(expression))))
    entry_text.set(expression)

def log():
    global expression
    expression = str(math.log10(float(expression)))
    entry_text.set(expression)

def sqrt():
    global expression
    expression = str(math.sqrt(float(expression)))
    entry_text.set(expression)

# ================= UI =================
entry_text = tk.StringVar()
entry = tk.Entry(root, textvariable=entry_text, font=("Arial", 22), bd=10, relief="sunken", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

frame = tk.Frame(root)
frame.pack()

buttons = [
    ("sin", sin), ("cos", cos), ("tan", tan), ("√", sqrt),
    ("7", lambda: press(7)), ("8", lambda: press(8)), ("9", lambda: press(9)), ("/", lambda: press("/")),
    ("4", lambda: press(4)), ("5", lambda: press(5)), ("6", lambda: press(6)), ("*", lambda: press("*")),
    ("1", lambda: press(1)), ("2", lambda: press(2)), ("3", lambda: press(3)), ("-", lambda: press("-")),
    ("0", lambda: press(0)), (".", lambda: press(".")), ("+", lambda: press("+")), ("=", calculate),
    ("log", log), ("C", clear), ("⌫", backspace)
]

row = 0
col = 0

for text, command in buttons:
    btn = tk.Button(frame, text=text, width=8, height=3, font=("Arial", 12), command=command)
    btn.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()
