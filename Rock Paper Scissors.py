import random
import tkinter as tk
from tkinter import messagebox
root=tk.Tk()
root.geometry("600x300")
root.title("Rock Paper Scissors")
btn_font = ("Arial", 16)
w=0
loss=0
d=0
t1=f"Draws: {d}\nWins: {w}\nLosses: {loss}"
def play(choice):
    global w
    global loss
    global d
    names = {1: "Rock", 2: "Paper", 3: "Scissors"}
    comp=random.randint(1,3)
    ch=choice
    if (ch == comp):
                t="It's a Draw!!,You chose "+names[ch]+" Computer chose "+names[comp]
                d+=1
    elif ((ch == 1 and comp == 3) or (ch==2 and comp==1) or(ch==3 and comp==2)):
        t="You Win!!,You chose "+names[ch]+" Computer chose "+names[comp]
        w+=1
    else:
        t="You Lose!!,You chose "+names[ch]+" Computer chose "+names[comp]
        loss+=1
    t1=f"Draws: {d}\nWins: {w}\nLosses: {loss}"
    resf.config(text=t1)
    res.config(text=t)

def clearscore():
    global w
    global loss
    global d
    loss=0
    w=0
    d=0
    t="Score cleared!!"
    t1=f"Draws: {d}\nWins: {w}\nLosses: {loss}"
    resf.config(text=t1)
    res.config(text=t)
    
def exitsc():
    root.destroy()

l=tk.Label(root, text="Play Rock Paper Scissors",font=btn_font)
r = tk.Button(root, text="""Rock
✊""", width=10,font=btn_font,command=lambda: play(1))
p = tk.Button(root, text="""Paper
✋""", width=10,font=btn_font,command=lambda: play(2))
s = tk.Button(root, text="""Scissors
✌""", width=10,font=btn_font,command=lambda: play(3))
res=tk.Label(root, text="",font=btn_font)
resf=tk.Label(root, text=t1,font=btn_font)
cs = tk.Button(root, text="Clear Score" ,width=10,font=btn_font,command=clearscore)
es = tk.Button(root, text="Exit" ,width=10,font=btn_font,command=exitsc)
l.grid(row=0,column=0,columnspan=3)
r.grid(row=1,column=0)
p.grid(row=1,column=1)
s.grid(row=1,column=2)
res.grid(row=2,column=0,columnspan=3)
resf.grid(row=3,column=0,columnspan=3)
cs.grid(row=4,column=1)
es.grid(row=4,column=2)
root.mainloop()