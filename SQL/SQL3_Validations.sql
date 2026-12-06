-- SQL DAY3-validations
/*
DEFAULT
PRIMARY KEY
UNIQUE
CHECK
AUTO_INCREMENT
*/
-- SHOW DATABASES;
USE mirza_sons;
-- SHOW TABLES;
CREATE TABLE IF NOT EXISTS orders(
order_id INT PRIMARY KEY AUTO_INCREMENT,
pname VARCHAR(50) NOT NULL,
price DECIMAL(7,2) NOT NULL CHECK(price>=0 AND price<=10000),
qty TINYINT NOT NULL CHECK(qty>0 AND qty<=10),
order_time TIMESTAMP UNIQUE DEFAULT CURRENT_TIMESTAMP,
customer_id INT NOT NULL
);

SHOW TABLES;
-- ALTER TABLE orders
-- MODIFY COLUMN price DECIMAL(7,2) NOT NULL CHECK(price>=5000 AND price<=150000);
DESCRIBE orders;
-- INSERT INTO orders(pname,price,qty,customer_id) VALUES("OPPO NOTE 11",9000,2,123);
-- INSERT INTO orders(pname,price,qty,customer_id) VALUES("VIVO NOTE 12",8000,2,125);
-- INSERT INTO orders(pname,price,qty,customer_id) VALUES("Samsung S25 Ultra",143000,4,127);
SELECT * FROM orders;






