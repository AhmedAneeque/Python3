# This is the screen for Supplier entry
from tkinter import *
from tkinter import messagebox,ttk
from db_script import conn

# --------Function----------
def open_cust_entry():
    root = Tk()
    root.geometry("770x680+350+15")
    root.config(bg="#F1F3F5")
    root.overrideredirect(TRUE)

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


    def Sumbit_Customer():
        Cust_id = Customer_id.get().strip()
        name = Customer_name.get().strip()
        ph_no = Customer_ph_no.get().strip()
        city = Customer_city.get().strip()

        if not Cust_id or not name or not ph_no or not city:
            messagebox.showwarning("Missing Info", "Please fill all fields.")
            return

        else:
            # Customer insert
            cursor=conn.cursor()
            cust_ins='''
            INSERT INTO Customer(c_id,cname,ph_no,City)
            VALUES(%s,%s,%s,%s)
            '''
            Cu=(Cust_id,name,ph_no,city)

            cursor.execute(cust_ins,Cu)
            conn.commit()

            cursor.execute("SELECT * FROM Customer")
            for x in cursor.fetchall():
                print(x)
            messagebox.showinfo("Saved", "Customer added successfully!", parent=root)
            
            Customer_id.delete(0, END)
            Customer_name.delete(0, END)
            Customer_ph_no.delete(0, END)
            Customer_city.delete(0, END)

    Cust_entry = Frame(root, bg="#F1F3F5", padx=15, pady=15)
    Cust_entry.place(relx=0.5, rely=0.5, anchor=CENTER)

    #Heading
    H51=Label(Cust_entry,text="Customer Entry",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H51.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    # Customer_id
    L51=Label(Cust_entry,text="Customer_id : ",**label_style,justify="left",anchor="w")
    L51.grid(row=1,column=0)
    Customer_id=Entry(Cust_entry,**entry_style)
    Customer_id.grid(row=1,column=1,padx=10,pady=10)

    #Customer name
    L52=Label(Cust_entry,text="Customer Name : ",**label_style,justify="left",anchor="w")
    L52.grid(row=2,column=0)
    Customer_name=Entry(Cust_entry,**entry_style)
    Customer_name.grid(row=2,column=1,padx=10,pady=10)

    #Customer phone number
    L53=Label(Cust_entry,text="Customer Phone No : ",**label_style,justify="left",anchor="w")
    L53.grid(row=3,column=0)
    Customer_ph_no=Entry(Cust_entry,**entry_style)
    Customer_ph_no.grid(row=3,column=1,padx=10,pady=10)

    #Customer City
    L54=Label(Cust_entry,text="Customer City : ",**label_style,justify="left",anchor="w")
    L54.grid(row=4,column=0)
    Customer_city=Entry(Cust_entry,**entry_style)
    Customer_city.grid(row=4,column=1,padx=10,pady=10)

    #Buttons
    # b51=Button(Cust_entry,text="Submit",font=("Arial",15,"bold"), padx=30,command=Sumbit_Customer)
    # b51.grid(row=5,column=0,padx=15)
    # b52=Button(Cust_entry,text="Exit",font=("Arial",15,"bold"), padx=30,command=root.destroy)
    # b52.grid(row=5,column=1,padx=15)

    b51 = Button(Cust_entry,text="Submit",font=("Arial", 15, "bold"),width=12,bg="#198754",fg="white",
        activebackground="#157347",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=Sumbit_Customer)
    b51.grid(row=5, column=0, pady=(25, 5), padx=10)

    b52 = Button(Cust_entry,text="Exit",font=("Arial", 15, "bold"),width=12,bg="#DC3545",fg="white",
        activebackground="#B02A37",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=root.destroy)
    b52.grid(row=5, column=1, pady=(25, 5), padx=10)

    root.mainloop()
# open_cust_entry()