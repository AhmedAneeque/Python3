# This is the main application screen

from tkinter import *
from tkinter import ttk, messagebox

from Supp_entry_screen import *
from Supp_List_screen import *
from Prod_entry import *
from Prod_List import *
from Cust_Entry import *
from Cust_List import *
from Stock_Entry import *
from Stock_List import *

from Sales_Entry import *
from Sales_List import *


# ---------------- MAIN WINDOW ----------------

root = Tk()
root.title("Footwears")
root.geometry("680x650")
root.config(bg="#F1F3F5")
# root.resizable(False, False)


# ---------------- FUNCTIONS ------------------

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

def Display_Sales_Entry():  
    open_sales_entry()

def Display_Sales_Record():
    open_sales_List()


# ---------------- HEADING ----------------

H1 = Label(root,text="FootWears",font=("Cambria", 32, "bold"),fg="#1E2A5F",bg="#F1F3F5")
H1.pack(pady=20)


# ---------------- BUTTON STYLE ----------------

button_style = {
    "font": ("Arial", 14, "bold"),
    "width": 22,
    "height": 2,
    "bg": "#DCE6F1",
    "fg": "#172554",
    "activebackground": "#BCCDE0",
    "relief": "raised",
    "bd": 2,
    "cursor": "hand2"
}


# ---------------- MAIN BUTTON FRAME ----------------

main_frame = Frame(root, bg="#F1F3F5")
main_frame.pack(pady=5)


# ---------------- SUPPLIER BUTTONS ----------------

b1 = Button(
    main_frame,
    text="Supplier Entry",
    command=Display_Supplier_Entry,
    **button_style
)
b1.grid(row=0, column=0, padx=12, pady=8)

b2 = Button(
    main_frame,
    text="Supplier Records",
    command=Display_Supplier_Record,
    **button_style
)
b2.grid(row=0, column=1, padx=12, pady=8)


# ---------------- PRODUCT BUTTONS ----------------

b3 = Button(
    main_frame,
    text="Product Entry",
    command=Display_Product_Entry,
    **button_style
)
b3.grid(row=1, column=0, padx=12, pady=8)

b4 = Button(
    main_frame,
    text="Product Records",
    command=Display_Product_Record,
    **button_style
)
b4.grid(row=1, column=1, padx=12, pady=8)


# ---------------- CUSTOMER BUTTONS ----------------

b5 = Button(
    main_frame,
    text="Customer Entry",
    command=Display_Customer_Entry,
    **button_style
)
b5.grid(row=2, column=0, padx=12, pady=8)

b6 = Button(
    main_frame,
    text="Customer Records",
    command=Display_Customer_Record,
    **button_style
)
b6.grid(row=2, column=1, padx=12, pady=8)


# ---------------- PURCHASE / STOCK BUTTONS ----------------

b7 = Button(
    main_frame,
    text="Purchase Entry",
    command=Display_Stock_Entry,
    **button_style
)
b7.grid(row=3, column=0, padx=12, pady=8)

b8 = Button(
    main_frame,
    text="Stock Summary",
    command=Display_Stock_Record,
    **button_style
)
b8.grid(row=3, column=1, padx=12, pady=8)


# ---------------- SALES BUTTONS ----------------

b9 = Button(
    main_frame,
    text="Sales Entry",
    command=Display_Sales_Entry,
    **button_style
)
b9.grid(row=4, column=0, padx=12, pady=8)

b10 = Button(
    main_frame,
    text="Sales Records",
    command=Display_Sales_Record,
    **button_style
)
b10.grid(row=4, column=1, padx=12, pady=8)


# ---------------- EXIT BUTTON ----------------

b11 = Button(
    root,
    text="Exit",
    font=("Arial", 14, "bold"),
    width=15,
    height=1,
    bg="#DC3545",
    fg="white",
    activebackground="#B02A37",
    command=root.destroy,
    cursor="hand2"
)
b11.pack(pady=15)


# ---------------- MAIN LOOP ----------------

root.mainloop()