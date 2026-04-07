import tkinter as tk

# Create window
root = tk.Tk()
root.title("Real Calculator")
root.geometry("320x450")
root.resizable(False, False)

# Entry (display)
entry = tk.Entry(root, width=16, font=("Arial", 28), bd=5, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=10)

# Expression variable
expression = ""

# Button click
def click(value):
    global expression
    expression += str(value)
    entry.delete(0, tk.END)
    entry.insert(0, expression)

# Clear
def clear():
    global expression
    expression = ""
    entry.delete(0, tk.END)

# Backspace
def backspace():
    global expression
    expression = expression[:-1]
    entry.delete(0, tk.END)
    entry.insert(0, expression)

# Calculate
def equal():
    global expression
    try:
        result = str(eval(expression))   # full expression support
        entry.delete(0, tk.END)
        entry.insert(0, result)
        expression = result
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        expression = ""

# Buttons layout
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
]

# Create buttons
for (text, row, col) in buttons:
    if text == '=':
        action = equal
    else:
        action = lambda x=text: click(x)

    tk.Button(root, text=text, width=5, height=2,
              font=("Arial", 16), command=action).grid(row=row, column=col, padx=5, pady=5)

# Extra buttons
tk.Button(root, text="C", width=5, height=2, font=("Arial", 16),
          command=clear).grid(row=5, column=0, padx=5, pady=5)

tk.Button(root, text="⌫", width=5, height=2, font=("Arial", 16),
          command=backspace).grid(row=5, column=1, padx=5, pady=5)

# Run app
root.mainloop()