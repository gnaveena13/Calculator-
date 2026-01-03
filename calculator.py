#Calculator Task

import tkinter as tk
from tkinter import messagebox

def calculate(op):
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())
        
        if op == "+" :
            result = n1 + n2    
        elif op == "-":
            result = n1 - n2 
        elif  op == "*":
            result = n1 * n2
        elif op == "/":
            if n2 == 0:
                messagebox.showerror("Error", "Division by zero not allowed")
                return
            result = n1 / n2
            
        result_label.config(text = "Result:" + str(result))
    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers")
        
        
window = tk.Tk()
window.title("Calculator")
window.geometry("300x300")
window.config(bg= "brown")

tk.Label(window, text = "Number 1", bg="black", fg="white").pack()
entry1 = tk.Entry(window, bg = "#222222", fg="white",insertbackground = "white")
entry1.pack()

tk.Label(window, text = "Number 2", bg = "black", fg = "white").pack()
entry2 = tk.Entry(window, bg = "#222222", fg = "white", insertbackground="white")
entry2.pack()

btn_style = {
    "bg": "#333333",
    "fg": "white",
    "width": 15
}

tk.Button(window, text = "ADD", command = lambda:calculate('+'), **btn_style).pack(pady = 3)
tk.Button(window, text = "SUBTRACT", command = lambda: calculate('-'), **btn_style).pack(pady = 3)
tk.Button(window, text = "MULTIPLY", command= lambda:calculate('*'), **btn_style).pack(pady=3)
tk.Button(window, text="DIVIDE", command = lambda: calculate('/'), **btn_style).pack(pady =3)

result_label = tk.Label(window, text = "Result:" , bg="black", fg="white", font=("Arial", 12))
result_label.pack(pady=10)

window.mainloop()
