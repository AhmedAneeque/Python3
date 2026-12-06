-- SQL DAY 2
CREATE DATABASE IF NOT EXISTS company; 
SHOW DATABASES;
USE company;
/*CREATE TABLE IF NOT EXISTS orders(
order_id INT AUTO_INCREMENT PRIMARY KEY,
product_name VARCHAR(50) NOT NULL,
price DECIMAL(10,2) NOT NULL,
city VARCHAR(20) DEFAULT "Mumbai",
qty SMALLINT NOT NULL,
order_year YEAR ,
order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)*/
SHOW TABLES;
DESCRIBE orders;
-- INSERT INTO orders(product_name,price,city,qty,order_year,order_time) VALUES("Monitor",3400,"Malegaon",4,2026,'2026-11-25 11:00:00')
-- INSERT INTO orders(product_name,price,qty,order_year) VALUES("Keyboard",800,4,2026)
SELECT * FROM orders;