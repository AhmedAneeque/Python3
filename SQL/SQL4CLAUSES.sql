-- SQL DAY 4 
USE company;

-- SELECT * FROM orders;
-- SELECT product_name FROM orders;
-- SELECT product_name,price,qty FROM orders;

-- SELECT * FROM orders
-- WHERE qty=4;

-- SELECT product_name,city FROM orders
-- Where city='Malegaon';

-- we can use logical and comparison operators
-- SELECT * FROM orders
-- WHERE city='Mumbai' AND qty=4;

-- SELECT * FROM orders
-- WHERE qty!=5;
-- SELECT * FROM orders
-- WHERE qty<5;

-- SELECT * FROM orders
-- WHERE price>3000 AND price<9000;

-- SELECT * FROM orders
-- ORDER BY product_name ASC;

-- SELECT * FROM orders
-- ORDER BY city DESC;

-- SELECT * FROM orders
-- ORDER BY product_name ASC ,city DESC;

SELECT * FROM orders 
LIMIT 2;