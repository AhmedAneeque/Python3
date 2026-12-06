-- CREATE DATABASE Paras_book_store; 
SHOW DATABASES;
USE Paras_book_store;

/*
CREATE TABLE book_data(
book_id INT,
book_name VARCHAR(50),
author VARCHAR(50),
year_publish INT,
price DECIMAL(10,2)
)
*/
SHOW TABLES;
DESCRIBE book_data;
-- INSERT INTO book_data(book_id,book_name,author,year_publish,price) VALUES(1, 'Rich Dad Poor Dad', 'Robert Kiyosaki', 1997, 350.00),
-- (2, 'Atomic Habits', 'James Clear', 2018, 450.00)
SELECT * FROM book_data;
