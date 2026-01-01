import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

root = tk.Tk()
root.title("Contacts")

def addcontact():
    n = name.get()
    num = number.get()
    em = email.get()
    adr = adress.get()

    if ("@" not in em or em.endswith(".com") == False):
        messagebox.showwarning("Warning", "Please enter a valid email")
    elif (len(num) != 10 or num.isnumeric() == False or num.startswith('0')):
        messagebox.showwarning("Warning", "Please enter a valid Phone number")
    elif (n == "" or num == "" or em == "" or adr == ""):
        messagebox.showwarning("Warning", "Please check")
    else:
        tlb.insert("", "end", values=(n, num, em, adr))
        clear_entries()

def updatecontact():
    selected = tlb.selection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a contact to update")
        return

    n = name.get()
    num = number.get()
    em = email.get()
    adr = adress.get()

    if ("@" not in em or em.endswith(".com") == False):
        messagebox.showwarning("Warning", "Please enter a valid email")
    elif (len(num) != 10 or num.isnumeric() == False):
        messagebox.showwarning("Warning", "Please enter a valid Phone number")
    elif (n == "" or num == "" or em == "" or adr == ""):
        messagebox.showwarning("Warning", "Please check")
    else:
        tlb.item(selected, values=(n, num, em, adr))
        clear_entries()

def deletecontact():
    selected = tlb.selection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a contact to delete")
    else:
        tlb.delete(selected)
        clear_entries()

def clear_entries():
    name.delete(0, tk.END)
    number.delete(0, tk.END)
    email.delete(0, tk.END)
    adress.delete(0, tk.END)

def fill_entries(event):
    selected = tlb.selection()
    if selected:
        values = tlb.item(selected, "values")
        clear_entries()
        name.insert(0, values[0])
        number.insert(0, values[1])
        email.insert(0, values[2])
        adress.insert(0, values[3])


l1 = tk.Label(root, text="Contact list", font=("Times New Roman", 15))
namel = tk.Label(root, text="Name: ", font=("Times New Roman", 12))
numberl = tk.Label(root, text="Number: ", font=("Times New Roman", 12))
emaill = tk.Label(root, text="Email: ", font=("Times New Roman", 12))
adressl = tk.Label(root, text="Adress: ", font=("Times New Roman", 12))


name = tk.Entry(root, width=20, font=("Times New Roman", 12))
number = tk.Entry(root, width=20, font=("Times New Roman", 12))
email = tk.Entry(root, width=20, font=("Times New Roman", 12))
adress = tk.Entry(root, width=20, font=("Times New Roman", 12))


addb = tk.Button(root, text="Add", width=10, font=("Times New Roman", 12), command=addcontact)
updb = tk.Button(root, text="Update", width=10, font=("Times New Roman", 12), command=updatecontact)
delb = tk.Button(root, text="Delete", fg="red", width=10, font=("Times New Roman", 12), command=deletecontact)


columns = ("name", "phone", "email", "adress")
tlb = ttk.Treeview(root, columns=columns, show="headings")
tlb.heading("name", text="Name")
tlb.heading("phone", text="Phone Number")
tlb.heading("email", text="Email")
tlb.heading("adress", text="Adress")
tlb.bind("<<TreeviewSelect>>", fill_entries)


l1.grid(row=0, column=0, columnspan=3)
namel.grid(row=1, column=0)
numberl.grid(row=2, column=0)
emaill.grid(row=3, column=0)
adressl.grid(row=4, column=0)

name.grid(row=1, column=1, columnspan=2)
number.grid(row=2, column=1, columnspan=2)
email.grid(row=3, column=1, columnspan=2)
adress.grid(row=4, column=1, columnspan=2)

addb.grid(row=5, column=0)
updb.grid(row=5, column=1)
delb.grid(row=5, column=2)

tlb.grid(row=1, column=3, rowspan=5)

root.mainloop()
