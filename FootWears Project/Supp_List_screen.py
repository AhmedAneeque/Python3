from tkinter import *

def open_Supp_List():

    supp_entry=Tk()
    supp_entry.title("Supplier Records Screen")

    #Heading
    H11=Label(supp_entry,text="Supplier Entry",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H11.grid(row=0,column=0,columnspan=2, pady=(20, 10))


    supp_entry.mainloop()