# This is the screen for Sales entry

from db_script import conn
from tkinter import *
from tkinter import messagebox

# --------Function----------

def open_sales_entry():

    sales_entry = Tk()
    sales_entry.title("Sales Entry Screen")

    def Submit_sales():

        sid = Sales_id.get().strip()
        cid = Customer_id.get().strip()
        pid = Product_id.get().strip()
        qty = Quantity.get().strip()

        if not sid or not cid or not pid or not qty:
            messagebox.showwarning("Missing Info", "Please fill all fields.")
            return

        cursor = conn.cursor()

        Sales_ins = '''
        INSERT INTO sales(sid,cid,pid,quantity)
        VALUES(%s,%s,%s,%s)
        '''

        S1 = (sid, cid, pid, qty)

        cursor.execute(Sales_ins, S1)
        conn.commit()

        Sales_id.delete(0, END)
        Customer_id.delete(0, END)
        Product_id.delete(0, END)
        Quantity.delete(0, END)

    # Heading
    H51 = Label(sales_entry, text="Sales Entry",font=("Cambria", 32, "bold"), fg="#1E2A5F")
    H51.grid(row=0, column=0, columnspan=2, pady=(20, 10))

    # Sales ID
    L51 = Label(sales_entry, text="Sales ID : ",font=("Cambria", 24, "bold"))
    L51.grid(row=1, column=0)
    Sales_id = Entry(sales_entry, font=("Cambria", 24, "bold"), width=20)
    Sales_id.grid(row=1, column=1, padx=10, pady=10)

    # Customer ID
    L52 = Label(sales_entry, text="Customer ID : ",font=("Cambria", 24, "bold"))
    L52.grid(row=2, column=0)
    Customer_id = Entry(sales_entry, font=("Cambria", 24, "bold"), width=20)
    Customer_id.grid(row=2, column=1, padx=10, pady=10)

    # Product ID
    L53 = Label(sales_entry, text="Product ID : ",font=("Cambria", 24, "bold"))
    L53.grid(row=3, column=0)
    Product_id = Entry(sales_entry, font=("Cambria", 24, "bold"), width=20)
    Product_id.grid(row=3, column=1, padx=10, pady=10)

    # Quantity
    L54 = Label(sales_entry, text="Quantity : ",font=("Cambria", 24, "bold"))
    L54.grid(row=4, column=0)
    Quantity = Entry(sales_entry, font=("Cambria", 24, "bold"), width=20)
    Quantity.grid(row=4, column=1, padx=10, pady=10)

    # Buttons
    b51 = Button(sales_entry, text="Submit",font=("Arial", 15, "bold"), padx=30,command=Submit_sales)
    b51.grid(row=5, column=0, padx=15)

    b52 = Button(sales_entry, text="Exit",font=("Arial", 15, "bold"), padx=30,command=sales_entry.destroy)
    b52.grid(row=5, column=1, padx=15)

    sales_entry.mainloop()
