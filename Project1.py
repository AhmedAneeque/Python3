import mysql.connector

conn=mysql.connector.connect(
    host="Localhost",
    user="root",
    password="bismillah",
    database="Footwears"
    )
mycursor=conn.cursor()
'''
mycursor.execute("CREATE DATABASE IF NOT EXISTS Footwears")
mycursor.execute("SHOW DATABASES")
for x in mycursor:
    print(x)
'''
## Suppliers Table ##
supp='''
    CREATE TABLE Suppliers(
    s_id INT PRIMARY KEY AUTO_INCREMENT,
    sname VARCHAR(50) NOT NULL,
    Products VARCHAR(50) NOT NULL,
    price DECIMAL(10,2) NOT NULL
    )
    '''
'''
mycursor.execute(supp)
mycursor.execute("SHOW TABLES")
for x in mycursor:
    print(x)
'''
# mycursor.execute("""
#     ALTER TABLE Suppliers
#     ADD COLUMN phone_no VARCHAR(15)
# """)
# conn.commit()

supi='''
    INSERT INTO Suppliers(sname,Products,price,phone_no)
    VALUES("Ajay","Asex",5500,354593)
'''
'''
mycursor.execute(supi)
conn.commit()

mycursor.execute("SELECT * FROM Suppliers")
for x in mycursor:
    print(x)
'''

## Products Table ##
prod='''
    CREATE TABLE Products(
    pr_id INT PRIMARY KEY AUTO_INCREMENT,
    Products VARCHAR(50) NOT NULL,
    price DECIMAL(10,2) NOT NULL
    )AUTO_INCREMENT=10000;
    '''
'''
mycursor.execute(prod)
mycursor.execute("SHOW TABLES")
for x in mycursor:
    print(x)
'''

## Purchase Table ##
purc='''
    CREATE TABLE Purchase(
    p_id INT PRIMARY KEY AUTO_INCREMENT,
    s_id INT ,
    pr_id INT,
    qty SMALLINT NOT NULL,
    purchase_date TIME_STAMP DEFAULT CURRENT_TIMESTAMP
    FOREIGN KEY (s_id) REFERENCE Suppliers(s_id),
    FOREIGN KEY (pr_id) REFERENCE Products(pr_id)    
    )AUTO_INCREMENT=5000;
    '''
'''
mycursor.execute(purc)
mycursor.execute("SHOW TABLES")
for x in mycursor:
    print(x)
'''


conn.close()