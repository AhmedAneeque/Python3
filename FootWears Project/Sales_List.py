# This is the screen for Sales records

from tkinter import *
from tkinter import ttk
from db_script import conn

def open_sales_List():

    root = Tk()
    root.geometry("770x680+350+15")
    root.config(bg="#F1F3F5")
    root.overrideredirect(TRUE)

    Sales_List = Frame(root, bg="#F1F3F5", padx=15, pady=15)
    Sales_List.place(relx=0.5, rely=0.5, anchor=CENTER)


    # Heading
    H61 = Label(Sales_List, text="Sales Records",font=("Cambria", 32, "bold"), fg="#1E2A5F")
    H61.grid(row=0, column=0, pady=(20, 10))

    # TreeView Declaration
    mycols = ["Sales_id", "Customer_id", "Product_id", "Quantity"]

    tree1 = ttk.Treeview(Sales_List, columns=mycols,show="headings", height=5)

    # Create Columns
    tree1.column("Sales_id", anchor=CENTER, width=100)
    tree1.column("Customer_id", anchor=CENTER, width=120)
    tree1.column("Product_id", anchor=CENTER, width=120)
    tree1.column("Quantity", anchor=CENTER, width=100)

    # Create Column Headings
    tree1.heading("Sales_id", text="Sales ID")
    tree1.heading("Customer_id", text="Customer ID")
    tree1.heading("Product_id", text="Product ID")
    tree1.heading("Quantity", text="Quantity")

    # Fetch data from MySQL
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sales")
    data = cursor.fetchall()

    # Insert data into Treeview
    for x in data:
        tree1.insert("", END, values=x)

    tree1.grid(row=1, column=0, padx=15, pady=15)

    # Exit Button
    b65 = Button(Sales_List, text="Exit",font=("Arial", 15, "bold"),width=12,bg="#DC3545",fg="white",
        activebackground="#B02A37",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=root.destroy)
    b65.grid(row=5, column=0, padx=25, pady=2)

    root.mainloop()