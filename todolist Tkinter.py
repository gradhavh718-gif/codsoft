import tkinter as tk
from tkinter import messagebox
root=tk.Tk()
root.title("To-Do List application")
def addtask():
    t=taskentry.get()
    if(t=="" or t.isspace()):
        messagebox.showwarning("Warning","Please enter a valid task")
    else:
        tlb.insert(tk.END,"⏰"+t)
        taskentry.delete(0,tk.END)
def deletetask():
    try:
        taskindex=tlb.curselection()[0]
        tlb.delete(taskindex)
    except:
        messagebox.showwarning("Warning","Please select a task to delete")
        
def completed():
    try:
        taskindex=tlb.curselection()[0]
        s="✔"+tlb.get(taskindex)[1:]
        tlb.delete(taskindex)
        tlb.insert(taskindex,s)
    except:
        messagebox.showwarning("Warning","Please select a task")
        
l1=tk.Label(root, text="My To-Do List", font=("Times New Roman", 15))
taskentry=tk.Entry(root,width=30,font=("Times New Roman", 12))
ab = tk.Button(root, text="Add", width=5, command=addtask)
tlb = tk.Listbox(root, width=30, height=10)
cb = tk.Button(root, text="Completed!!", width=15, command=completed)
db = tk.Button(root, text="Delete Task", width=15, command=deletetask)
ls=tk.Label(root,text="")
l2=tk.Label(root,text="""LEGEND
⏰-Pending task
✔-Completed task""",borderwidth=2, relief="solid", font=("Times New Roman", 10))

l1.grid(row=0,column=0)
taskentry.grid(row=1,column=0)
ab.grid(row=1,column=1)
tlb.grid(row=2,column=0)
cb.grid(row=3,column=0)
db.grid(row=4,column=0)
ls.grid(row=5,column=0)
l2.grid(row=6,column=0)
root.mainloop()
