# This is the screen for Supplier entry
from tkinter import *
from tkinter import messagebox
from db_script import conn

# --------Function----------
def open_Supp_entry():

    supp_entry=Tk()
    supp_entry.title("Supplier Entry Screen")

    def Sumbit_Supplier():
        pid = Supplier_id.get().strip()
        name = Supplier_name.get().strip()
        ph_no = Supplier_ph_no.get().strip()
        product = Supplier_product.get().strip()

        if not pid or not name or not ph_no or not product:
            messagebox.showwarning("Missing Info", "Please fill all fields.")
            return

        else:
            # Suppliers insert
            cursor=conn.cursor()
            Supp_ins='''
            INSERT INTO Suppliers(s_id,sname,ph_no,Products)
            VALUES(%s,%s,%s,%s)
            '''
            Su=(pid,name,ph_no,product)
            
            cursor.execute(Supp_ins,Su)
            conn.commit()
            
            cursor.execute("SELECT * FROM Suppliers")
            for x in cursor.fetchall():
                print(x)

            Supplier_id.delete(0, END)
            Supplier_name.delete(0, END)
            Supplier_ph_no.delete(0, END)
            Supplier_product.delete(0, END)            


        
    #Heading
    H11=Label(supp_entry,text="Supplier Entry",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H11.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    # supplier_id
    L11=Label(supp_entry,text="Supplier_id : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L11.grid(row=1,column=0)
    Supplier_id=Entry(supp_entry,font=("Cambria",24,"bold"),width=20)
    Supplier_id.grid(row=1,column=1,padx=10,pady=10)

    #Supplier name
    L12=Label(supp_entry,text="Supplier Name : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L12.grid(row=2,column=0)
    Supplier_name=Entry(supp_entry,font=("Cambria",24,"bold"),width=20)
    Supplier_name.grid(row=2,column=1,padx=10,pady=10)

    #Supplier phone number
    L13=Label(supp_entry,text="Supplier Phone No : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L13.grid(row=3,column=0)
    Supplier_ph_no=Entry(supp_entry,font=("Cambria",24,"bold"),width=20)
    Supplier_ph_no.grid(row=3,column=1,padx=10,pady=10)

    #Supplier Product
    L14=Label(supp_entry,text="Supplier Product : ",font=("Cambria",24,"bold"),justify="left",anchor="w")
    L14.grid(row=4,column=0)
    Supplier_product=Entry(supp_entry,font=("Cambria",24,"bold"),width=20)
    Supplier_product.grid(row=4,column=1,padx=10,pady=10)

    #Buttons
    b11=Button(supp_entry,text="Submit",font=("Arial",15,"bold"), padx=30,command=Sumbit_Supplier)
    b11.grid(row=5,column=0,padx=15)
    b12=Button(supp_entry,text="Exit",font=("Arial",15,"bold"), padx=30,command=supp_entry.destroy)
    b12.grid(row=5,column=1,padx=15)

    supp_entry.mainloop()
