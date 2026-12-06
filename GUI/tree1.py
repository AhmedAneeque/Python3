from tkinter import *
from tkinter import ttk,messagebox
import csv

root=Tk()
root.title("Students Data")
root.configure(bg="#E0FFDC")
root.resizable(False,False)

#Function
def Show_Data():
    with open("employee.csv","r") as f1:
        csvReader=csv.reader(f1)
        # if csvReader
        next(csvReader)
        for lines in csvReader:
            # print(lines)
            tree1.insert("",END,values=(lines[0],lines[1],lines[2],lines[3]))
        # else:
        #     messagebox.showerror("Info Not Found","Data Not Found,Add data!")


#Heading
H1=Label(root,text="Student Data",font=("Cambria",30,"bold"),fg="#1E2A5F",bg="#E0FFDC")
H1.grid(row=0,column=0,columnspan=2)

#TreeView Declaration
mycols=["Sr. No","Name","Gender","Age"]
tree1=ttk.Treeview(root,columns=mycols,show="headings",height=5)

#Create Columns
tree1.column("Sr. No",anchor=CENTER,width=100)
tree1.column("Name",anchor=CENTER,width=150)
tree1.column("Gender",anchor=CENTER,width=50)
tree1.column("Age",anchor=CENTER,width=50)

#Create Column Headings
tree1.heading("Sr. No",text="Serial No")
tree1.heading("Name",text="Student Name")
tree1.heading("Gender",text="Gender")
tree1.heading("Age",text="Student Age")
'''
#Add data into the rows
sr=[1,2,3,4,5]
names=["Abdullah","Aiman","Zaid","Sana","Zeba"]
gender=["Male","Male","Male","Female","Female"]
ages=[18,19,17,19,46]

for i in range(len(sr)):
    tree1.insert("",END,values=(sr[i],names[i],gender[i],ages[i]))

#Total students
total=Label(root,text="Total Students: "+str(len(sr)),
            font=("Cambria",14,"bold"),bg="#E0FFDC")

total.grid(row=2,column=0,pady=10)
'''
tree1.grid(row=1,column=0,padx=15,pady=15)
#Button
btn=Button(root,text="Populate Data",command=Show_Data)
btn.grid(row=2,column=0)

root.mainloop()