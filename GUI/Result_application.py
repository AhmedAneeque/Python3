from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import csv

# ---------------- MAIN WINDOW ----------------
root=Tk()
root.title("Student Details") 
# root.geometry("650x850")
# root.configure(bg="#DCFFFF")
root.resizable(False, False)


# ---------------- FUNCTIONS ---------------------
# total=""
# percentage=""
# grade=""

def display():
    print("Your form is Submitted Successfully")
    '''
    with open("Student_Details.csv","w") as f1:
        pass
    '''
    total = eng.get() + ur.get() + math.get()
    percentage = total / 3

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "Fail"

    with open("Student_Details.csv", "a") as f1:
        w = csv.writer(f1)
        w.writerow([st.get(), roll.get(), gender.get(), cls.get(),eng.get(), ur.get(), math.get(),
        total, round(percentage, 2), grade])
    messagebox.showinfo("Success", "Student Details Saved Successfully")
    # second_screen()
    # return total,grade,percentage

def reset():
    st.set(""),roll.set(1),gender.set("Male"),cls.set("First"),eng.set(0),ur.set(0),math.set(0)

'''
def second_screen():
    screen = Toplevel(root)
    screen.title("Student Result")
    screen.geometry("500x400")

    Label(screen, text="Student Result",font=("Cambria", 25, "bold"),fg="#1E2A5F").pack(pady=20)
    Label(screen, text=f"Student Name: {st.get()}",font=("Cambria", 16)).pack(pady=5)
    Label(screen, text=f"Roll Number: {roll.get()}",font=("Cambria", 16)).pack(pady=5)
    Label(screen, text=f"Total Marks: {total}",font=("Cambria", 16)).pack(pady=5)
    Label(screen, text=f"Percentage: {percentage}%",font=("Cambria", 16)).pack(pady=5)
    Label(screen, text=f"Grade: {grade}",font=("Cambria", 16, "bold")).pack(pady=5)
    Button(screen, text="Close",font=("Arial", 13, "bold"),command=screen.destroy).pack(pady=20)
'''

# ---------------- VARIABLES ----------------
st=StringVar()
roll=IntVar(value=1)
cls=StringVar(value="First")
eng=IntVar()
ur=IntVar()
math=IntVar()
gender=StringVar(value="Male")

# ---------------- PERSONAL DETAILS ----------------

#Heading
H1=Label(root,text="Student Registry Form",font=("Cambria",30,"bold"),fg="#1E2A5F")
H1.grid(row=0,column=0,columnspan=2)

#Username
L1=Label(root,text="Student_Name:",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L1.grid(row=1,column=0)
Student_Name=Entry(root,font=("Cambria",16,"bold"),textvariable=st,width=20)
Student_Name.grid(row=1,column=1,padx=10,pady=10)

#Roll_number
L2=Label(root,text="Roll_Number :",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L2.grid(row=2,column=0)
Roll_Number=ttk.Spinbox(root,from_=1,to=50,textvariable=roll,font=("Cambria",12,"bold"))
Roll_Number.grid(row=2,column=1)

#Gender
L3=Label(root,text="Enter Gender :",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L3.grid(row=3,column=0)

r1=Radiobutton(root,text="Male",value="Male",variable=gender,font=("Cambria",16,"bold"),justify="left",anchor="w",width=20)
r1.grid(row=4,column=0,padx=10)
r2=Radiobutton(root,text="Female",value="Female",variable=gender,font=("Cambria",16,"bold"),justify="left",anchor="w",width=20)
r2.grid(row=4,column=1,padx=10)

#Class
L4=Label(root,text="Class :",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L4.grid(row=5,column=0)
Class=ttk.Combobox(root,values=["First","Second","Third","Fourth","Fifth","Sixth","Seventh","Eighth","Nineth","Tenth"],textvariable=cls,font=("Cambria",12,"bold"))
Class.grid(row=5,column=1)

#Subjects
L5=Label(root,text="Enter Marks:",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L5.grid(row=6,column=0)

#English
L6=Label(root,text="    English:",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L6.grid(row=7,column=0)
English=Entry(root,font=("Cambria",16,"bold"),textvariable=eng,width=20)
English.grid(row=7,column=1,padx=10,pady=10)

#Urdu
L7=Label(root,text="    Urdu:",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L7.grid(row=8,column=0)
Urdu=Entry(root,font=("Cambria",16,"bold"),textvariable=ur,width=20)
Urdu.grid(row=8,column=1,padx=10,pady=10)

#Maths
L8=Label(root,text="    Maths:",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L8.grid(row=9,column=0)
Maths=Entry(root,font=("Cambria",16,"bold"),textvariable=math,width=20)
Maths.grid(row=9,column=1,padx=10,pady=10)

# ---------------- BUTTONS ----------------
B1=Button(root,text="Submit",font=("Arial",15,"bold"),bg="Green",fg="White",command=display,justify="left",anchor="w",width=10,padx=15)
B1.grid(row=10,column=0)

B2=Button(root,text="Reset",font=("Arial",15,"bold"),bg="Red",fg="White",command=reset,justify="left",anchor="w",width=10,padx=15)
B2.grid(row=10,column=1)


root.mainloop()