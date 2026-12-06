import mysql.connector
# try:
conn=mysql.connector.connect(
    host="Localhost",
    user="root",
    password="bismillah",
    database="coms"
    )
mycursor=conn.cursor()
'''
    mycursor.execute("CREATE DATABASE IF NOT EXISTS coms")
    mycursor.execute("SHOW DATABASES")
    for x in mycursor:
        print(x)
'''
q='''
    CREATE TABLE products(
    pid INT PRIMARY KEY AUTO_INCREMENT,
    pname VARCHAR(50) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock_qty INT NOT NULL,
    supplier_name VARCHAR(50) NOT NULL
    )
    '''
'''
mycursor.execute(q)
mycursor.execute("SHOW TABLES")
for x in mycursor:
    print(x)
'''

qi='''
    INSERT INTO products(pname,price,stock_qty,supplier_name)
    VALUES("POCO x8 pro",40000,4,"IQOO")
'''

# mycursor.execute(qi)
# conn.commit()

# mycursor.execute("SELECT * FROM products")
"""
c=float(input("Enter the highest price : "))
sn=input("Enter Supplier name: ")
q1='''SELECT * FROM  products WHERE supplier_name=%s AND price<=%s'''
mycursor.execute(q1,(sn,c,))
for x in mycursor.fetchall():
    print(x)
"""
# Insert many or multiple records 
"""
records=(["Web camera",2500,10,"Intex"],
         ["Power Cable",120,7,"Frontech"],
         ["Mouse",300,6,"Logitech"],
         ["SSD 256",4500,4,"Samsung"],
         ["SSD NVME 256",5500,4,"Sandisk"],
         ["HDD 1TB",7500,2,"WD"],
         ["Keyboard",340,7,"Logitech"]
         )
q2='''
    INSERT INTO products(pname,price,stock_qty,supplier_name)
    VALUES(%s,%s,%s,%s)

'''
mycursor.executemany(q2,records)
conn.commit()

# Update
sup=input("Enter supplier name to update :")
mycursor.execute("UPDATE products SET price=price+0.1*price WHERE supplier_name=%s",(sup,))

# Delete
de="DELETE FROM products WHERE pid=5"
mycursor.execute(de)
conn.commit()
"""
mycursor.execute("SELECT * FROM products")
for x in mycursor.fetchall():
    print(x)

conn.close()

# except:
#     print("Unable to load a file")