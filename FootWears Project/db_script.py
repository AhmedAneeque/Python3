import mysql.connector

conn=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="fware"
    )

cursor=conn.cursor()
# cursor.execute("CREATE DATABASE fware")

## Products Table ##
q1='''
CREATE TABLE products
(
pid INT PRIMARY KEY,
pname VARCHAR(50) NOT NULL,
pcategory VARCHAR(50) NOT NULL,
price DECIMAL(10,2) NOT NULL
)
'''
'''
cursor.execute(q1)
cursor.execute("SHOW TABLES")
for x in cursor:
    print(x)
'''

## Suppliers Table ##
supp='''
    CREATE TABLE Suppliers(
    s_id INT PRIMARY KEY,
    sname VARCHAR(50) NOT NULL,
    ph_no VARCHAR(20) NOT NULL,
    Products VARCHAR(50) NOT NULL
    )
    '''
'''
cursor.execute(supp)
cursor.execute("SHOW TABLES")
for x in cursor:
    print(x)
'''
# cursor.execute("DROP TABLE suppliers")

## Customer Table ##
cust='''
    CREATE TABLE Customer(
    c_id INT PRIMARY KEY ,
    cname VARCHAR(50) NOT NULL,
    ph_no VARCHAR(20) NOT NULL,
    City VARCHAR(20) NOT NULL
    )
    '''
'''
cursor.execute(cust)
cursor.execute("SHOW TABLES")
for x in cursor:
    print(x)
'''

## Stock Table ##
st='''
    CREATE TABLE Stock(
    p_id INT PRIMARY KEY ,
    Qty SMALLINT NOT NULL,
    Date VARCHAR(20) NOT NULL
    )
    '''
'''
cursor.execute(st)
cursor.execute("SHOW TABLES")
for x in cursor:
    print(x)
'''

# Suppliers insert

Supp_ins='''
INSERT INTO Suppliers(s_id,sname,ph_no,Products)
VALUES(%s,%s,%s,%s)
'''
S1=(101,"Ajay",9876785500,"Adidas")
S2=(102,"Rahul",85464554,"Puma")
S3=(103,"Raju",9876785500,"Woodland")
S4=(104,"Ali",564687456,"Nike")

'''
cursor.execute(Supp_ins,S4)
conn.commit()
'''
# cursor.execute("SELECT * FROM Suppliers")
# for x in cursor:
#     print(x)


# Products insert
Prod_ins='''
INSERT INTO products(pid,pname,pcategory,price)
VALUES(%s,%s,%s,%s)
'''
P1=(1001,"Adidas","Sneakers",5500)
P2=(1002,"Puma","Sneakers",4500)
P3=(1003,"Woodland","Boots",7500)
P4=(1004,"Nike","Sneakers",10500)
P5=(1005,"Puma","Sports",3500)
'''
cursor.execute(Prod_ins,P5)
conn.commit()
'''
# cursor.execute("SELECT * FROM products")
# for x in cursor:
#     print(x)


# Customer insert
cust_ins='''
INSERT INTO Customer(c_id,cname,ph_no,City)
VALUES(%s,%s,%s,%s)
'''
C1=(10001,"Ahmed",6546456378,"Malegaon")
C2=(10002,"Raju",5467675679,"Pune")
C3=(10003,"Ammar",5454115647,"Mumbai")
C4=(10004,"Arhan",6546456398,"Malegaon")

# cursor.execute(cust_ins,C3)
# conn.commit()

# cursor.execute("SELECT * FROM Customer")
# for x in cursor:
#     print(x)

## Sales Table ##
sale='''CREATE TABLE sales (
    sid VARCHAR(20) PRIMARY KEY,
    Cust_id INT,
    pid INT,
    quantity INT,
    sale_date DATE,
    total_amount DECIMAL(10,2),

    FOREIGN KEY (Cust_id) REFERENCES customer(c_id),
    FOREIGN KEY (pid) REFERENCES products(pid)
)'''

# cursor.execute(sale)
# cursor.execute("SHOW TABLES")
# for x in cursor:
#     print(x)

##Purchase Table##
purc='''CREATE TABLE Purchase(
    purchase_id INT PRIMARY KEY AUTO_INCREMENT,
    Product_name VARCHAR(50),
    Product_price DECIMAL(10,2),
    quantity INT,
    Supplier_name VARCHAR(30),
    purc_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    Amount DECIMAL(15,2) GENERATED ALWAYS AS (Product_price*quantity) STORED
)'''

# cursor.execute(purc)
# cursor.execute("SHOW TABLES")
# for x in cursor:
#     print(x)