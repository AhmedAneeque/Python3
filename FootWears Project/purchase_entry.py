from tkinter import *
from tkinter import messagebox
from db_script import conn


# --------Function----------
def open_purchase_entry():

    root = Tk()
    root.geometry("770x680+350+15")
    root.config(bg="#F1F3F5")
    root.overrideredirect(TRUE)

    purchase_entry = Frame(root, bg="#F1F3F5", padx=15, pady=15)
    purchase_entry.place(relx=0.5, rely=0.5, anchor=CENTER)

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
    
    def Sumbit_Purchase():
        # purc_id = purchase_id.get().strip()
        Prod_name = Product_name.get().strip()
        Prod_price = Product_price.get().strip()
        Prod_qty = Product_qty.get().strip()
        Supp_name = Supplier_name.get().strip()

        if not Prod_name or not Prod_price or not Prod_qty or not Supp_name:
            messagebox.showwarning("Missing Info", "Please fill all fields.")
            return

        else:
            cursor=conn.cursor()
            # Purchase insert
            purchase_ins='''
            INSERT INTO Purchase(Prod_name,Prod_price,Prod_qty,Supp_name)
            VALUES(%s,%s,%s,%s)'''
        
            pd=(Prod_name,Prod_price,Prod_qty,Supp_name)
            
            cursor.execute(purchase_ins,pd)
            conn.commit()

            a='''SELECT * FROM purchase'''
            cursor.execute(a)
            for x in cursor.fetchall():
                print(x)

            messagebox.showinfo("Saved", "Purchase record added successfully!", parent=root)
            # purchase_id.delete(0, END)
            Product_name.delete(0, END)
            Product_price.delete(0, END)
            Product_qty.delete(0, END)
            Supplier_name.delete(0, END)

        
    #Heading
    H71=Label(purchase_entry,text="Purchase Entry",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H71.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    # purchase_id
    # L71=Label(purchase_entry,text="purchase_id : ",**label_style,justify="left",anchor="w")
    # L71.grid(row=1,column=0)
    # purchase_id=Entry(purchase_entry,**entry_style)
    # purchase_id.grid(row=1,column=1,padx=10,pady=10)

    # Product_name
    L72=Label(purchase_entry,text="Stock Qty : ",**label_style,justify="left",anchor="w")
    L72.grid(row=1,column=0)
    Product_name=Entry(purchase_entry,**entry_style)
    Product_name.grid(row=1,column=1,padx=10,pady=10)

    #Product_price
    L73=Label(purchase_entry,text="Stocking Date: ",**label_style,justify="left",anchor="w")
    L73.grid(row=2,column=0)
    Product_price=Entry(purchase_entry,**entry_style)
    Product_price.grid(row=2,column=1,padx=10,pady=10)

    #quantity
    L73=Label(purchase_entry,text="quantity: ",**label_style,justify="left",anchor="w")
    L73.grid(row=3,column=0)
    Product_qty=Entry(purchase_entry,**entry_style)
    Product_qty.grid(row=3,column=1,padx=10,pady=10)

    #Supplier_name
    L74=Label(purchase_entry,text="quantity: ",**label_style,justify="left",anchor="w")
    L74.grid(row=4,column=0)
    Supplier_name=Entry(purchase_entry,**entry_style)
    Supplier_name.grid(row=4,column=1,padx=10,pady=10)

    #Buttons
    b71=Button(purchase_entry,text="Submit",font=("Arial",15,"bold"),width=12,bg="#198754",fg="white",
        activebackground="#157347",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=Sumbit_Purchase)
    b71.grid(row=5,column=0,pady=(25, 5), padx=10)

    b72=Button(purchase_entry,text="Exit",font=("Arial",15,"bold"),width=12,bg="#DC3545",fg="white",
        activebackground="#B02A37",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=root.destroy)
    b72.grid(row=5,column=1,pady=(25, 5), padx=10)
    

    root.mainloop()