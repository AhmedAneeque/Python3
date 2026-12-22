# This is the screen for Supplier entry
from tkinter import *
from tkinter import messagebox,ttk
from db_script import conn

# --------Function----------
def open_cust_entry():

    Cust_entry=Tk()
    Cust_entry.title("Customer Entry Screen")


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

            Customer_id.delete(0, END)
            Customer_name.delete(0, END)
            Customer_ph_no.delete(0, END)
            Customer_city.delete(0, END)


        
    #Heading
    H51=Label(Cust_entry,text="Customer Entry",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H51.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    # Customer_id
    L51=Label(Cust_entry,text="Customer_id : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L51.grid(row=1,column=0)
    Customer_id=Entry(Cust_entry,font=("Cambria",24,"bold"),width=20)
    Customer_id.grid(row=1,column=1,padx=10,pady=10)

    #Customer name
    L52=Label(Cust_entry,text="Customer Name : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L52.grid(row=2,column=0)
    Customer_name=Entry(Cust_entry,font=("Cambria",24,"bold"),width=20)
    Customer_name.grid(row=2,column=1,padx=10,pady=10)

    #Customer phone number
    L53=Label(Cust_entry,text="Customer Phone No : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L53.grid(row=3,column=0)
    Customer_ph_no=Entry(Cust_entry,font=("Cambria",24,"bold"),width=20)
    Customer_ph_no.grid(row=3,column=1,padx=10,pady=10)

    #Customer City
    L54=Label(Cust_entry,text="Customer City : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L54.grid(row=4,column=0)
    Customer_city=Entry(Cust_entry,font=("Cambria",24,"bold"),width=20)
    Customer_city.grid(row=4,column=1,padx=10,pady=10)

    #Buttons
    b51=Button(Cust_entry,text="Submit",font=("Arial",15,"bold"), padx=30,command=Sumbit_Customer)
    b51.grid(row=5,column=0,padx=15)
    b52=Button(Cust_entry,text="Exit",font=("Arial",15,"bold"), padx=30,command=Cust_entry.destroy)
    b52.grid(row=5,column=1,padx=15)

    
    Cust_entry.mainloop()
# open_cust_entry()