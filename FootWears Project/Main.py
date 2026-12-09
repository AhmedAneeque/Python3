#This is the main application  screen

from tkinter import *
from tkinter import ttk,messagebox
from Supp_entry_screen import *

# ---------------- MAIN WINDOW ----------------
root=Tk()
root.title("Footwears")
# root.geometry("550x400")

# ---------------FUUNCTIONS------------------

def Display_Supplier_Entry():
    open_Supp_entry()

def Display_Supplier_List():
    pass



# ---------------- PERSONAL DETAILS ----------------
#Heading
H1=Label(root,text="FootWears",font=("Cambria",32,"bold"),fg="#1E2A5F")
H1.grid(row=0,column=0,columnspan=4, pady=(20, 10))

# Suppliers 
# sup_box = Frame(root, bg=CARD_COLOR, padx=20, pady=15)
# sup_box.grid(row=1, column=0, columnspan=2, padx=15, pady=10, sticky="nsew")

S1=Label(root,text="Suppliers",font=("Cambria",24,"bold"),pady=8)
S1.grid(row=1,column=0,columnspan=2)
b1=Button(root,text="Entry",font=("Arial",15,"bold"), padx=30,command=Display_Supplier_Entry)
b1.grid(row=2,column=0,padx=15)
b3=Button(root,text="List",font=("Arial",15,"bold"), padx=30,command=Display_Supplier_List)
b3.grid(row=2,column=1,padx=(0,30),pady=2)

# Products 
# prod_box = Frame(root, bg=CARD_COLOR, padx=20, pady=15)
# prod_box.grid(row=1, column=2, columnspan=2, padx=15, pady=10, sticky="nsew")

S2=Label(root,text="Products",font=("Cambria",24,"bold"),padx=25,pady=25)
S2.grid(row=1,column=2,columnspan=2)
b2=Button(root,text="Entry",font=("Arial",15,"bold"),padx=30,pady=2)
b2.grid(row=2,column=2,padx=15)
b4=Button(root,text="List",font=("Arial",15,"bold"),padx=30,pady=2)
b4.grid(row=2,column=3,padx=(0,30),pady=2)

# Customer 
S1=Label(root,text="Customer",font=("Cambria",24,"bold"),padx=25,pady=25)
S1.grid(row=3,column=0,columnspan=2)
b1=Button(root,text="Entry",font=("Arial",15,"bold"),padx=30,pady=2)
b1.grid(row=4,column=0,padx=15)
b3=Button(root,text="List",font=("Arial",15,"bold"),padx=30,pady=2)
b3.grid(row=4,column=1,padx=(0,30),pady=2)

# Stock 
S2=Label(root,text="Stock",font=("Cambria",24,"bold"),padx=25,pady=25)
S2.grid(row=3,column=2,columnspan=2)
b2=Button(root,text="Entry",font=("Arial",15,"bold"),padx=30,pady=2)
b2.grid(row=4,column=2,padx=15)
b4=Button(root,text="List",font=("Arial",15,"bold"),padx=30,pady=2)
b4.grid(row=4,column=3,padx=(0,30),pady=2)

root.mainloop()