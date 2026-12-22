# This is the screen for Product entry
from db_script import conn
from tkinter import *
from tkinter import messagebox

# --------Function----------
def open_prod_entry():

    prod_entry=Tk()
    prod_entry.title("Product Entry Screen")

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

            Product_id.delete(0, END)
            Product_name.delete(0, END)
            Product_price.delete(0, END)
            Product_category.delete(0, END)

        
    #Heading
    H31=Label(prod_entry,text="Product Entry",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H31.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    # Product_id
    L31=Label(prod_entry,text="Product_id : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L31.grid(row=1,column=0)
    Product_id=Entry(prod_entry,font=("Cambria",24,"bold"),width=20)
    Product_id.grid(row=1,column=1,padx=10,pady=10)

    #Product name
    L32=Label(prod_entry,text="Product Name : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L32.grid(row=2,column=0)
    Product_name=Entry(prod_entry,font=("Cambria",24,"bold"),width=20)
    Product_name.grid(row=2,column=1,padx=10,pady=10)

    #Product Price
    L33=Label(prod_entry,text="Product Price : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L33.grid(row=3,column=0)
    Product_price=Entry(prod_entry,font=("Cambria",24,"bold"),width=20)
    Product_price.grid(row=3,column=1,padx=10,pady=10)

    #Product Category
    L34=Label(prod_entry,text="Product Category : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L34.grid(row=4,column=0)
    Product_category=Entry(prod_entry,font=("Cambria",24,"bold"),width=20)
    Product_category.grid(row=4,column=1,padx=10,pady=10)

    #Buttons
    b31=Button(prod_entry,text="Submit",font=("Arial",15,"bold"), padx=30,command=Sumbit_product)
    b31.grid(row=5,column=0,padx=15)
    b32=Button(prod_entry,text="Exit",font=("Arial",15,"bold"), padx=30,command=prod_entry.destroy)
    b32.grid(row=5,column=1,padx=15)
    

    
    prod_entry.mainloop()
