# This is the screen for Supplier entry
from tkinter import *
from tkinter import messagebox
from db_script import conn

# --------Function----------
def open_Supp_entry():

    root = Tk()
    root.geometry("770x680+350+15")
    root.config(bg="#F1F3F5")
    root.overrideredirect(TRUE)

    supp_entry = Frame(root, bg="#F1F3F5", padx=15, pady=15)
    supp_entry.place(relx=0.5, rely=0.5, anchor=CENTER)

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

            messagebox.showinfo("Saved", "Customer added successfully!", parent=root)
            Supplier_id.delete(0, END)
            Supplier_name.delete(0, END)
            Supplier_ph_no.delete(0, END)
            Supplier_product.delete(0, END)            


        
    #Heading
    H11=Label(supp_entry,text="Supplier Entry",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H11.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    # supplier_id
    L11=Label(supp_entry,text="Supplier_id : ",**label_style,justify="left",anchor="w")
    L11.grid(row=1,column=0)
    Supplier_id=Entry(supp_entry,**entry_style)
    Supplier_id.grid(row=1,column=1,padx=10,pady=10)

    #Supplier name
    L12=Label(supp_entry,text="Supplier Name : ",**label_style,justify="left",anchor="w")
    L12.grid(row=2,column=0)
    Supplier_name=Entry(supp_entry,**entry_style)
    Supplier_name.grid(row=2,column=1,padx=10,pady=10)

    #Supplier phone number
    L13=Label(supp_entry,text="Supplier Phone No : ",**label_style,justify="left",anchor="w")
    L13.grid(row=3,column=0)
    Supplier_ph_no=Entry(supp_entry,**entry_style)
    Supplier_ph_no.grid(row=3,column=1,padx=10,pady=10)

    #Supplier Product
    L14=Label(supp_entry,text="Supplier Product : ",**label_style,justify="left",anchor="w")
    L14.grid(row=4,column=0)
    Supplier_product=Entry(supp_entry,**entry_style)
    Supplier_product.grid(row=4,column=1,padx=10,pady=10)

    #Buttons
    b11=Button(supp_entry,text="Submit",font=("Arial",15,"bold"),width=12,bg="#198754",fg="white",
        activebackground="#157347",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=Sumbit_Supplier)
    b11.grid(row=5,column=0,pady=(25, 5), padx=10)

    b12=Button(supp_entry,text="Exit",font=("Arial",15,"bold"),width=12,bg="#DC3545",fg="white",
        activebackground="#B02A37",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=root.destroy)
    b12.grid(row=5,column=1,pady=(25, 5), padx=10)

    root.mainloop()
