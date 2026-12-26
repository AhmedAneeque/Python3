from tkinter import *
from tkinter import ttk
from db_script import conn

def open_Cust_List():

    root = Tk()
    root.geometry("770x680+350+15")
    root.config(bg="#F1F3F5")
    root.overrideredirect(TRUE)

    style = ttk.Style(root)
    style.theme_use("clam")
    # style.configure("Treeview", font=("Segoe UI", 11), rowheight=30)
    # style.configure(
    #     "Treeview.Heading",
    #     font=("Segoe UI", 12, "bold"),
    #     background="#1E2A5F",
    #     foreground="white",
    # )

    Cust_List = Frame(root, bg="#F1F3F5", padx=15, pady=15)
    Cust_List.place(relx=0.5, rely=0.5, anchor=CENTER)

    #Heading
    H61=Label(Cust_List,text="Customer Record",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H61.grid(row=0,column=0,columnspan=2, pady=(20, 10))

    #TreeView Declaration
    mycols=["Cust_id","Name","Ph_no","City"]
    tree1=ttk.Treeview(Cust_List,columns=mycols,show="headings",height=7)

    #Create Columns
    tree1.column("Cust_id",anchor=CENTER,width=100)
    tree1.column("Name",anchor=CENTER,width=150)
    tree1.column("Ph_no",anchor=CENTER,width=100)
    tree1.column("City",anchor=CENTER,width=70)

    #Create Column Headings
    tree1.heading("Cust_id",text="Customer_id")
    tree1.heading("Name",text="Name")
    tree1.heading("Ph_no",text="Ph_no")
    tree1.heading("City",text="City")

    # Fetch data from MySQL
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Customer")
    data = cursor.fetchall()

    # Insert data into Treeview
    for x in data:
        tree1.insert("", END, values=x)

    # for i in range(len(sr)):
    # tree1.insert("",END,values=(sr[i],names[i],gender[i],ages[i]))

    tree1.grid(row=1,column=0,padx=15,pady=15)

    b65=Button(Cust_List,text="Exit",font=("Arial",15,"bold"),width=12,bg="#DC3545",fg="white",
        activebackground="#B02A37",activeforeground="white",relief="flat",bd=0,cursor="hand2",command=root.destroy)
    b65.grid(row=5,column=0,padx=25,pady=2)

    root.mainloop()