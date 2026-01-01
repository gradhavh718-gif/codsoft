import tkinter as tk
from tkinter import messagebox
root=tk.Tk()
root.title("Calculator")
btn_font = ("Arial", 16)
c=tk.Entry(root,width=21,font=btn_font)
op=[]
symbols=["+","-","*","/"]
def button_pressed(value):
    c.insert(tk.END, value)

def clearc():
    c.delete(0, tk.END)
    
def docalc():
    try:
        result = eval(c.get())
        c.delete(0, tk.END)
        c.insert(tk.END, str(result))
    except:
        messagebox.showwarning("Warning","Please check Syntax")


dc = tk.Button(root, text="=", width=7, font=btn_font, command=docalc)
zero   = tk.Button(root, text="0", width=7, font=btn_font, command=lambda:button_pressed("0"))
one   = tk.Button(root, text="1", width=7, font=btn_font, command=lambda:button_pressed("1"))
two   = tk.Button(root, text="2", width=7, font=btn_font, command=lambda:button_pressed("2"))
three = tk.Button(root, text="3", width=7, font=btn_font, command=lambda:button_pressed("3"))
four  = tk.Button(root, text="4", width=7, font=btn_font, command=lambda:button_pressed("4"))
five  = tk.Button(root, text="5", width=7, font=btn_font, command=lambda:button_pressed("5"))
six   = tk.Button(root, text="6", width=7, font=btn_font, command=lambda:button_pressed("6"))
seven = tk.Button(root, text="7", width=7, font=btn_font, command=lambda:button_pressed("7"))
eight = tk.Button(root, text="8", width=7, font=btn_font, command=lambda:button_pressed("8"))
nine  = tk.Button(root, text="9", width=7, font=btn_font, command=lambda:button_pressed("9"))
dot   = tk.Button(root, text=".", width=7, font=btn_font, command=lambda:button_pressed("."))
clear  = tk.Button(root, text="Clear", width=7, font=btn_font, command=clearc)
add  = tk.Button(root, text="+", width=7, font=btn_font, command=lambda:button_pressed("+"))
sub  = tk.Button(root, text="-", width=7, font=btn_font, command=lambda:button_pressed("-"))
dev  = tk.Button(root, text="/", width=7, font=btn_font, command=lambda:button_pressed("/"))
mult  = tk.Button(root, text="*", width=7, font=btn_font, command=lambda:button_pressed("*"))

c.grid(row=0,column=0,columnspan=3)
dc.grid(row=0, column=3)
one.grid(row=1, column=0)
two.grid(row=1, column=1)
three.grid(row=1, column=2)
four.grid(row=2, column=0)
five.grid(row=2, column=1)
six.grid(row=2, column=2)
seven.grid(row=3, column=0)
eight.grid(row=3, column=1)
nine.grid(row=3, column=2)
add.grid(row=1,column=3)
sub.grid(row=2,column=3)
mult.grid(row=3,column=3)
dev.grid(row=4,column=3)
zero.grid(row=4, column=0)
dot.grid(row=4, column=1)
clear.grid(row=4, column=2)
root.mainloop()
