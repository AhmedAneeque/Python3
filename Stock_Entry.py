# This is the screen for Stock entry
from tkinter import *
from tkinter import messagebox
from db_script import conn


# --------Function----------
def open_Stock_entry():

    Stock_entry=Tk()
    Stock_entry.title("Stock Entry Screen")

    def Sumbit_Stock():
        p_id = Product_id.get().strip()
        qty = Stock_qty.get().strip()
        date = Stocking_Date.get().strip()

        if not p_id or not qty or not date:
            messagebox.showwarning("Missing Info", "Please fill all fields.")
            return

        else:
            cursor=conn.cursor()
            # Stock insert
            Stock_ins='''
            INSERT INTO stock(p_id,qty,date)
            VALUES(%s,%s,%s)'''
        
            st=(p_id,qty,date)
            
            cursor.execute(Stock_ins,st)
            conn.commit()

            a='''SELECT * FROM stock'''
            cursor.execute(a)
            for x in cursor.fetchall():
                print(x)

            Product_id.delete(0, END)
            Stock_qty.delete(0, END)
            Stocking_Date.delete(0, END)
        
    #Heading
    H71=Label(Stock_entry,text="Stock Entry",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H71.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    # Product_id
    L71=Label(Stock_entry,text="Product_id : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L71.grid(row=1,column=0)
    Product_id=Entry(Stock_entry,font=("Cambria",24,"bold"),width=20)
    Product_id.grid(row=1,column=1,padx=10,pady=10)

    #Product Qty
    L72=Label(Stock_entry,text="Stock Qty : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L72.grid(row=2,column=0)
    Stock_qty=Entry(Stock_entry,font=("Cambria",24,"bold"),width=20)
    Stock_qty.grid(row=2,column=1,padx=10,pady=10)

    #Date of Stock
    L73=Label(Stock_entry,text="Stocking Date: ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L73.grid(row=3,column=0)
    Stocking_Date=Entry(Stock_entry,font=("Cambria",24,"bold"),width=20)
    Stocking_Date.grid(row=3,column=1,padx=10,pady=10)

    #Buttons
    b71=Button(Stock_entry,text="Submit",font=("Arial",15,"bold"), padx=30,command=Sumbit_Stock)
    b71.grid(row=5,column=0,padx=15)
    b72=Button(Stock_entry,text="Exit",font=("Arial",15,"bold"), padx=30,command=Stock_entry.destroy)
    b72.grid(row=5,column=1,padx=15)
    

    Stock_entry.mainloop()