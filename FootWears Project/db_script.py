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
    Products VARCHAR(50) NOT NULL,
    price DECIMAL(10,2) NOT NULL
    )
    '''
'''
cursor.execute(supp)
cursor.execute("SHOW TABLES")
for x in cursor:
    print(x)
'''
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
# def create_connetion():
#     pass


