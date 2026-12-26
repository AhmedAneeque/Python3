# This is the screen for Sales entry

from db_script import conn
from tkinter import *
from tkinter import messagebox

# --------Function----------

def open_sales_entry():

    root = Tk()
    root.geometry("770x680+350+15")
    root.config(bg="#F1F3F5")
    root.overrideredirect(TRUE)

    sales_entry = Frame(root, bg="#F1F3F5", padx=15, pady=15)
    sales_entry.place(relx=0.5, rely=0.5, anchor=CENTER)

    label_style = {
      "font": ("Cambria", 26, "bold"),
      "fg": "#1E2A5F",
      "bg": "#F1F3F5"}

    entry_style = {
      "font": ("Cambria", 22),
      "width": 22,
      "bg": "white",
      "fg": "#111827",
      "relief": "solid",
      "bd": 1}
    
    def Submit_sales():

        sid = Sales_id.get().strip()
        Cust_id = Customer_id.get().strip()
        pid = Product_id.get().strip()
        qty = Quantity.get().strip()

        if not sid or not Cust_id or not pid or not qty:
            messagebox.showwarning("Missing Info", "Please fill all fields.")
            return

        cursor = conn.cursor()

        Sales_ins = '''
        INSERT INTO sales(sid, Cust_id, pid, quantity)
        VALUES(%s, %s, %s, %s)
        '''

        S1 = (sid, Cust_id, pid, qty)

        cursor.execute(Sales_ins, S1)
        conn.commit()
        messagebox.showinfo("Saved", "Customer added successfully!", parent=root)
        
        Sales_id.delete(0, END)
        Customer_id.delete(0, END)
        Product_id.delete(0, END)
        Quantity.delete(0, END)

    # Heading
    H51 = Label(sales_entry, text="Sales Entry",font=("Cambria", 32, "bold"), fg="#1E2A5F")
    H51.grid(row=0, column=0, columnspan=2, pady=(20, 10))

    # Sales ID
    L51 = Label(sales_entry, text="Sales ID : ",**label_style)
    L51.grid(row=1, column=0)
    Sales_id = Entry(sales_entry, **entry_style)
    Sales_id.grid(row=1, column=1, padx=10, pady=10)

    # Customer ID
    L52 = Label(sales_entry, text="Customer ID : ",**label_style)
    L52.grid(row=2, column=0)
    Customer_id = Entry(sales_entry, **entry_style)
    Customer_id.grid(row=2, column=1, padx=10, pady=10)

    # Product ID
    L53 = Label(sales_entry, text="Product ID : ",**label_style)
    L53.grid(row=3, column=0)
    Product_id = Entry(sales_entry, **entry_style)
    Product_id.grid(row=3, column=1, padx=10, pady=10)

    # Quantity
    L54 = Label(sales_entry, text="Quantity : ",**label_style)
    L54.grid(row=4, column=0)
    Quantity = Entry(sales_entry,**entry_style)
    Quantity.grid(row=4, column=1, padx=10, pady=10)

    # Buttons
    b51 = Button(sales_entry, text="Submit",font=("Arial", 15, "bold"),width=12,bg="#198754",fg="white",
        activebackground="#157347",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=Submit_sales)
    b51.grid(row=5, column=0,pady=(25, 5), padx=10)

    b52 = Button(sales_entry, text="Exit",font=("Arial", 15, "bold"),width=12,bg="#DC3545",fg="white",
        activebackground="#B02A37",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=root.destroy)
    b52.grid(row=5, column=1, pady=(25, 5), padx=10)

    root.mainloop()
