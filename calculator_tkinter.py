import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("300x400")
window.resizable(False, False)
entry = tk.Entry(
    window,
    width=18,
    font=("Arial", 20),
    borderwidth=5,
    relief="ridge",
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)
def button_click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
]

for text, row, col in buttons:
    if text == '=':
        btn = tk.Button(window, text=text, width=5, height=2,
                        font=("Arial", 14), command=calculate)
    else:
        btn = tk.Button(window, text=text, width=5, height=2,
                        font=("Arial", 14),
                        command=lambda t=text: button_click(t))
    btn.grid(row=row, column=col, padx=5, pady=5)

clear_btn = tk.Button(window, text="C", width=22, height=2,
                      font=("Arial", 14), command=clear)
clear_btn.grid(row=5, column=0, columnspan=4, pady=10)

window.mainloop()