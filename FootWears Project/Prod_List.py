from tkinter import *

def open_Prod_List():

    Prod_List=Tk()
    Prod_List.title("Product Records Screen")

    #Heading
    H41=Label(Prod_List,text="Product Record",font=("Cambria",32,"bold"),fg="#1E2A5F")
    H41.grid(row=0,column=0,columnspan=2, pady=(20, 10))


    Prod_List.mainloop()