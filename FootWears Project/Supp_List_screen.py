from tkinter import *
from tkinter import ttk
from db_script import conn

def open_Supp_List():

    root = Tk()
    root.geometry("770x680+350+15")
    root.config(bg="#F1F3F5")
    root.overrideredirect(TRUE)

    supp_List = Frame(root, bg="#F1F3F5", padx=15, pady=15)
    supp_List.place(relx=0.5, rely=0.5, anchor=CENTER)

    #Heading
    H21=Label(supp_List,text="Supplier Record",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H21.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    #TreeView Declaration
    mycols=["Supp_id","Name","Ph_no","Product"]
    tree1=ttk.Treeview(supp_List,columns=mycols,show="headings",height=5)

    #Create Columns
    tree1.column("Supp_id",anchor=CENTER,width=100)
    tree1.column("Name",anchor=CENTER,width=150)
    tree1.column("Ph_no",anchor=CENTER,width=100)
    tree1.column("Product",anchor=CENTER,width=100)

    #Create Column Headings
    tree1.heading("Supp_id",text="Supplier_id")
    tree1.heading("Name",text="Name")
    tree1.heading("Ph_no",text="Ph_no")
    tree1.heading("Product",text="Product")

    # Fetch data from MySQL
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Suppliers")
    data = cursor.fetchall()

    # Insert data into Treeview
    for x in data:
        tree1.insert("", END, values=x)    

    tree1.grid(row=1,column=0,padx=15,pady=15)

    b25=Button(supp_List,text="Exit",font=("Arial",15,"bold"),width=12,bg="#DC3545",fg="white",
        activebackground="#B02A37",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=root.destroy)
    b25.grid(row=5,column=0,padx=25,pady=2)

    root.mainloop()