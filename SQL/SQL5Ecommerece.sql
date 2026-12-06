-- SQL DAY5 DATABASE
CREATE DATABASE IF NOT EXISTS Ecommerece;
SHOW DATABASES;
USE Ecommerece;

CREATE TABLE IF NOT EXISTS customers(
cust_id INT AUTO_INCREMENT PRIMARY KEY,
cust_name VARCHAR(30) NOT NULL,
gender VARCHAR(10) CHECK(gender IN ('Male','Female')),
email VARCHAR(50) NOT NULL,
historys VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS products(
product_id INT AUTO_INCREMENT PRIMARY KEY,
product_name VARCHAR(50) NOT NULL,
category VARCHAR(30) NOT NULL,
price DECIMAL(10,2) NOT NULL,
stock_qty SMALLINT NOT NULL);

CREATE TABLE IF NOT EXISTS orders(
order_id INT AUTO_INCREMENT PRIMARY KEY,
product_id INT NOT NULL,
cust_id INT NOT NULL,
qty SMALLINT NOT NULL,
order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
SHOW TABLES;
DESCRIBE customers;
-- INSERT INTO customers(cust_name,gender,email,historys) VALUES('Rahul', 'Male', 'rahul@gmail.com', 'Electronics');
-- INSERT INTO customers(cust_name,gender,email,historys) VALUES('Anas', 'Male', 'Anas@gmail.com', 'Electronics');
-- INSERT INTO customers(cust_name,gender,email,historys) VALUES('Ahmed', 'Male', 'Ahmed@gmail.com', 'Electronics');
SELECT * FROM customers;

