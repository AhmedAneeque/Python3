# This is the screen for Product entry
from db_script import conn
from tkinter import *
from tkinter import messagebox

# --------Function----------
def open_prod_entry():

    root = Tk()
    root.geometry("770x680+350+15")
    root.config(bg="#F1F3F5")
    root.overrideredirect(TRUE)

    prod_entry = Frame(root, bg="#F1F3F5", padx=15, pady=15)
    prod_entry.place(relx=0.5, rely=0.5, anchor=CENTER)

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
    
    def Sumbit_product():
        pid = Product_id.get().strip()
        name = Product_name.get().strip()
        price = Product_price.get().strip()
        category = Product_category.get().strip()

        if not pid or not name or not price or not category:
            messagebox.showwarning("Missing Info", "Please fill all fields.")
            return

        else:
            cursor=conn.cursor()
            # Products insert
            Prod_ins='''
            INSERT INTO products(pid,pname,pcategory,price)
            VALUES(%s,%s,%s,%s)'''
        
            Pr=(pid,name,category,price)
            
            cursor.execute(Prod_ins,Pr)
            conn.commit()

            a='''SELECT * FROM products'''
            cursor.execute(a)
            for x in cursor.fetchall():
                print(x)

            messagebox.showinfo("Saved", "Customer added successfully!", parent=root)
            
            Product_id.delete(0, END)
            Product_name.delete(0, END)
            Product_price.delete(0, END)
            Product_category.delete(0, END)

        
    #Heading
    H31=Label(prod_entry,text="Product Entry",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H31.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    # Product_id
    L31=Label(prod_entry,text="Product_id : ",**label_style,justify="left",anchor="w")
    L31.grid(row=1,column=0)
    Product_id=Entry(prod_entry,**entry_style)
    Product_id.grid(row=1,column=1,padx=10,pady=10)

    #Product name
    L32=Label(prod_entry,text="Product Name : ",**label_style,justify="left",anchor="w")
    L32.grid(row=2,column=0)
    Product_name=Entry(prod_entry,**entry_style)
    Product_name.grid(row=2,column=1,padx=10,pady=10)

    #Product Price
    L33=Label(prod_entry,text="Product Price : ",**label_style,justify="left",anchor="w")
    L33.grid(row=3,column=0)
    Product_price=Entry(prod_entry,**entry_style)
    Product_price.grid(row=3,column=1,padx=10,pady=10)

    #Product Category
    L34=Label(prod_entry,text="Product Category : ",**label_style,justify="left",anchor="w")
    L34.grid(row=4,column=0)
    Product_category=Entry(prod_entry,**entry_style)
    Product_category.grid(row=4,column=1,padx=10,pady=10)

    #Buttons
    b31=Button(prod_entry,text="Submit",font=("Arial",15,"bold"),width=12,bg="#198754",fg="white",
        activebackground="#157347",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=Sumbit_product)
    b31.grid(row=5,column=0,pady=(25, 5), padx=10)

    b32=Button(prod_entry,text="Exit",font=("Arial",15,"bold"),width=12,bg="#DC3545",fg="white",
        activebackground="#B02A37",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=root.destroy)
    b32.grid(row=5,column=1,pady=(25, 5), padx=10)
    

    
    root.mainloop()
