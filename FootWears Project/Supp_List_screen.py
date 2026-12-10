from tkinter import *

def open_Supp_List():

    supp_List=Tk()
    supp_List.title("Supplier Records Screen")

    #Heading
    H21=Label(supp_List,text="Supplier Record",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H21.grid(row=0,column=0,columnspan=2, pady=(20, 10))


    supp_List.mainloop()