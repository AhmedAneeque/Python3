#This is the main application  screen

from tkinter import *
from tkinter import ttk,messagebox

from Supp_entry_screen import *
from Supp_List_screen import *
from Prod_entry import *
from Prod_List import *
from Cust_Entry import *
from Cust_List import *
from Stock_Entry import *
from Stock_List import *

# ---------------- MAIN WINDOW ----------------
root=Tk()
root.title("Footwears")
# root.geometry("550x400")

# ---------------FUUNCTIONS------------------

def Display_Supplier_Entry():
    open_Supp_entry()

def Display_Supplier_Record():
    open_Supp_List()

def Display_Product_Entry():
    open_prod_entry()

def Display_Product_Record():
    open_Prod_List()

def Display_Customer_Entry():
    open_cust_entry()

def Display_Customer_Record():
    open_Cust_List()

def Display_Stock_Entry():
    open_Stock_entry()

def Display_Stock_Record():
    open_Stock_List()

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
b3=Button(root,text="List",font=("Arial",15,"bold"), padx=30,command=Display_Supplier_Record)
b3.grid(row=2,column=1,padx=(0,30),pady=2)

# Products 
# prod_box = Frame(root, bg=CARD_COLOR, padx=20, pady=15)
# prod_box.grid(row=1, column=2, columnspan=2, padx=15, pady=10, sticky="nsew")

S2=Label(root,text="Products",font=("Cambria",24,"bold"),padx=25,pady=25)
S2.grid(row=1,column=2,columnspan=2)
b2=Button(root,text="Entry",font=("Arial",15,"bold"),padx=30,pady=2,command=Display_Product_Entry)
b2.grid(row=2,column=2,padx=15)
b4=Button(root,text="List",font=("Arial",15,"bold"),padx=30,pady=2,command=Display_Product_Record)
b4.grid(row=2,column=3,padx=(0,30),pady=2)

# Customer 
S1=Label(root,text="Customer",font=("Cambria",24,"bold"),padx=25,pady=25)
S1.grid(row=3,column=0,columnspan=2)
b1=Button(root,text="Entry",font=("Arial",15,"bold"),padx=30,pady=2,command=open_cust_entry)
b1.grid(row=4,column=0,padx=15)
b3=Button(root,text="List",font=("Arial",15,"bold"),padx=30,pady=2,command=Display_Customer_Record)
b3.grid(row=4,column=1,padx=(0,30),pady=2)

# Stock 
S2=Label(root,text="Stock",font=("Cambria",24,"bold"),padx=25,pady=25)
S2.grid(row=3,column=2,columnspan=2)
b2=Button(root,text="Entry",font=("Arial",15,"bold"),padx=30,pady=2,command=Display_Stock_Entry)
b2.grid(row=4,column=2,padx=15)
b4=Button(root,text="List",font=("Arial",15,"bold"),padx=30,pady=2,command=Display_Stock_Record)
b4.grid(row=4,column=3,padx=(0,30))

b5=Button(root,text="Exit",font=("Arial",15,"bold"), padx=30,command=root.destroy)
b5.grid(row=5,column=0,padx=25,pady=2,columnspan=4)

root.mainloop()