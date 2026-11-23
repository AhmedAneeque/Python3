from tkinter import *
from tkinter import messagebox
from tkinter import ttk
# ---------------- MAIN WINDOW ----------------
root=Tk()
root.title("Simple GUI") 
# root.geometry("650x850")
root.configure(bg="#DCFFFF")
root.resizable(False, False)

# ---------------- HEADING ----------------

heading = Label(
    root,
    text="REGISTRATION FORM",
    font=("Arial", 24, "bold"),
    bg="#1E2A5F",fg="white",pady=15)
heading.pack(fill="x", pady=10)

# ---------------- FORM FRAME ----------------
form = Frame(root, bg="#DCFFFF", padx=25, pady=15)
form.pack(padx=20, pady=10)

# ---------------- FUNCTIONS ---------------------
'''
with open("student_data.txt","w") as f1:
    pass
'''

def display():
    
    if un.get() == "" or em.get() == "" or no.get() == "" or pass1.get() == "" or pass2.get() == "" or edu.get()=="" or Age.get()=="" or gender.get() =="" :
        messagebox.showwarning("Warning", "Please fill all fields!")
        return
    elif pass1.get() != pass2.get():
        messagebox.showerror("Error", "Passwords do not match!")
        return
    else:
        messagebox.showinfo("Success", "Registration Successful!")
        '''
        print(f"Your details are \n username={un.get()} \n email={em.get()} \n number={no.get()} \n password={pass1.get()} \n Verify_password={pass2.get()}")
        print(f"Gender={gender.get()} ")
        print(f"Age=,{Age.get()}")
        print(f"Education=,{edu.get()}")
        '''
        skills=[]
        if python.get()==1:
            skills.append("Python")
        if sql.get()==1:
            skills.append("SQL")
        if java.get()==1:
            skills.append("Java")
        if html.get()==1:
            skills.append("HTML")

        if len(skills) == 0:
            print("No skills selected")
        else:
            print("Selected Skills:", skills)

        g=""
        if gender.get()=="Male":
            g="Male"
        elif gender.get()=="Female":
            g="Female"
        else:
            g="Blank"

        data=""
        data+=un.get()+"\t"+em.get()+"\t"+str(no.get())+"\t"+edu.get()+"\t"+str(Age.get())+"\t"+g+"\t"+str(skills)+"\t"+"\n"

        with open("Student_data.txt","a") as f2:
            f2.write(data)
            f2.close()

def display1():
    root.destroy()
    print("Exitted successfully")

# ---------------- VARIABLES ----------------
un=StringVar()
em=StringVar()
no=StringVar()
pass1=StringVar()
pass2=StringVar()
gender=StringVar(value='Male')
python=IntVar(value=0)
sql=IntVar(value=0)
java=IntVar(value=0)
html=IntVar(value=0)
edu=StringVar(value="None")
Age=IntVar(value=16)

# ---------------- PERSONAL DETAILS ----------------

#Username
L1=Label(form,text="Enter username:",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L1.grid(row=0,column=0)
username=Entry(form,font=("Cambria",16,"bold"),textvariable=un,width=20)
username.grid(row=0,column=1,padx=10,pady=10)

#Email
L2=Label(form,text="Enter email:",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L2.grid(row=1,column=0)
email=Entry(form,font=("Cambria",16,"bold"),textvariable=em)
email.grid(row=1,column=1,padx=10,pady=10)

#Mobile Number
L3=Label(form,text="Enter Mobile_Number: ",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L3.grid(row=2,column=0)
Mobile_Number=Entry(form,font=("Cambria",16,"bold"),textvariable=no)
Mobile_Number.grid(row=2,column=1,padx=10,pady=10)

#Education Combobox 
L8=Label(form,text="Select Education :",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L8.grid(row=3,column=0)
education=ttk.Combobox(form,values=["None","SSC","HSC","Diploma","BCA","BE","Bcom","Bsc"],textvariable=edu,font=("Cambria",12,"bold"))
education.grid(row=3,column=1)

#Age Spinbox
L9=Label(form,text="Select Age :",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L9.grid(row=5,column=0)
age=ttk.Spinbox(form,from_=16,to=30,textvariable=Age,font=("Cambria",12,"bold"))
age.grid(row=5,column=1)

#Gender
L6=Label(form,text="Enter Gender :",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L6.grid(row=7,column=0)

r1=Radiobutton(form,text="Male",value="Male",variable=gender,font=("Cambria",16,"bold"),justify="left",anchor="w",width=20)
r1.grid(row=8,column=0,padx=10)
r2=Radiobutton(form,text="Female",value="Female",variable=gender,font=("Cambria",16,"bold"),justify="left",anchor="w",width=20)
r2.grid(row=8,column=1,padx=10)
# r3=Radiobutton(form,text="Other",value="Other",variable=gender,font=("Cambria",16,"bold"))
# r3.grid(row=8,column=2,padx=10)

#Skills
L7=Label(form,text="Enter Skills :",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L7.grid(row=9,column=0)

c1=Checkbutton(form,text="Python",font=("Cambria",16,"bold"),variable=python,justify="left",anchor="w",width=20)
c1.grid(row=10,column=0)
c1=Checkbutton(form,text="SQL",font=("Cambria",16,"bold"),variable=sql,justify="left",anchor="w",width=20)
c1.grid(row=10,column=1)
c1=Checkbutton(form,text="Java",font=("Cambria",16,"bold"),variable=java,justify="left",anchor="w",width=20)
c1.grid(row=11,column=0)
c1=Checkbutton(form,text="HTML",font=("Cambria",16,"bold"),variable=html,justify="left",anchor="w",width=20)
c1.grid(row=11,column=1)

#Password
L4=Label(form,text="Enter Password:",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L4.grid(row=12,column=0)
password=Entry(form,font=("Cambria",16,"bold"),show="*",textvariable=pass1)
password.grid(row=12,column=1,padx=10,pady=10)

L5=Label(form,text="Verify Password:",font=("Cambria",16,"bold"),padx=10,pady=10,justify="left",anchor="w",width=20)
L5.grid(row=13,column=0)
Verify_password=Entry(form,font=("Cambria",16,"bold"),show="*",textvariable=pass2)
Verify_password.grid(row=13,column=1,padx=10,pady=10)

# ---------------- BUTTONS ----------------
B1=Button(form,text="Submit",font=("Arial",15,"bold"),bg="Green",fg="White",command=display,justify="left",anchor="w",width=10,padx=15)
B1.grid(row=14,column=0)
B2=Button(form,text="Exit",font=("Arial",15,"bold"),bg="Red",fg="White",command=display1,justify="left",anchor="w",width=10,padx=15)
B2.grid(row=14,column=1)

root.mainloop()
