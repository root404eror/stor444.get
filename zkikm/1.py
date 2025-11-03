import tkinter as tk
import math
root = tk.Tk()
root.title("آلة حاسبة احترافية")
root.geometry("420x600")
root.configure(bg="#1e1e2f")
equation = tk.StringVar()
entry = tk.Entry(root, textvariable=equation, font=("Arial", 24, "bold"),
                 bd=10, relief="flat", justify="right", bg="#2d2d3f", fg="white")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=20)
def press(num):
    equation.set(equation.get() + str(num))
def clear():
    equation.set("")
def backspace():
    equation.set(equation.get()[:-1])
def calculate():
    try:
        expr = equation.get().replace("×", "*").replace("÷", "/").replace("^", "**").replace("√", "math.sqrt")
        result = str(eval(expr))
        equation.set(result)
    except:
        equation.set("false")
frame = tk.Frame(root, bg="#1e1e2f")
frame.pack(expand=True, fill="both")
buttons = [
    ("C",0,0,"#e74c3c",clear), ("←",0,1,"#f39c12",backspace), ("%",0,2,"#3498db",lambda: press("%")), ("÷",0,3,"#3498db",lambda: press("÷")),
    ("7",1,0,"#34495e",lambda: press("7")), ("8",1,1,"#34495e",lambda: press("8")), ("9",1,2,"#34495e",lambda: press("9")), ("×",1,3,"#3498db",lambda: press("×")),
    ("4",2,0,"#34495e",lambda: press("4")), ("5",2,1,"#34495e",lambda: press("5")), ("6",2,2,"#34495e",lambda: press("6")), ("-",2,3,"#3498db",lambda: press("-")),
    ("1",3,0,"#34495e",lambda: press("1")), ("2",3,1,"#34495e",lambda: press("2")), ("3",3,2,"#34495e",lambda: press("3")), ("+",3,3,"#3498db",lambda: press("+")),
    ("0",4,0,"#34495e",lambda: press("0")), (".",4,1,"#34495e",lambda: press(".")), ("^",4,2,"#3498db",lambda: press("^")), ("=",4,3,"#2ecc71",calculate),
    ("√",5,0,"#9b59b6",lambda: press("√(")), ("(",5,1,"#7f8c8d",lambda: press("(")), (")",5,2,"#7f8c8d",lambda: press(")")), ("π",5,3,"#16a085",lambda: press(str(math.pi)))
]
for (text,row,col,color,cmd) in buttons:
    b = tk.Button(frame, text=text, font=("Arial", 20, "bold"),
                  command=cmd, bg=color, fg="white", bd=0, relief="flat")
    b.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
for i in range(6):
    frame.rowconfigure(i, weight=1)
for j in range(4):
    frame.columnconfigure(j, weight=1)
label = tk.Label(root, text="by trick", font=("Arial", 12, "bold"),
                 bg="#1e1e2f", fg="#aaa")
label.pack(side="bottom", pady=10)
root.mainloop()
