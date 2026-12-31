-- 1. CREATE AND SELECT DATABASE 

-- CREATE DATABASE elearning; 
USE elearning;

/*
-- 2. CREATE STUDENTS TABLE 
CREATE TABLE IF NOT EXISTS Students (    
student_id INT PRIMARY KEY,    
student_name VARCHAR(60) NOT NULL,    
gender VARCHAR(10),    
city VARCHAR(50),    
age INT );

-- 3. CREATE COURSES TABLE 
CREATE TABLE IF NOT EXISTS Courses (    
course_id INT PRIMARY KEY,    
course_name VARCHAR(60) NOT NULL,    
duration_months INT,    
course_fee DECIMAL(10,2) );

-- 4. CREATE ENROLLMENTS TABLE 
CREATE TABLE IF NOT EXISTS Enrollments (    
enrollment_id INT PRIMARY KEY,    
student_id INT,    
course_id INT,    
enrollment_date DATE,    
FOREIGN KEY (student_id) REFERENCES Students(student_id),    
FOREIGN KEY (course_id) REFERENCES Courses(course_id) );

-- 5. CREATE EMPLOYEES TABLE 
CREATE TABLE IF NOT EXISTS Employees (    
employee_id INT PRIMARY KEY,    
employee_name VARCHAR(60),    
designation VARCHAR(50),    
manager_id INT,    
FOREIGN KEY (manager_id) REFERENCES Employees(employee_id) );

-- 6. INSERT 20 STUDENT RECORDS 

INSERT INTO Students VALUES 
(1, 'Aarav Patil', 'Male', 'Malegaon', 20), 
(2, 'Sara Khan', 'Female', 'Malegaon', 19), 
(3, 'Rahul More', 'Male', 'Nashik', 21), 
(4, 'Ayesha Shaikh', 'Female', 'Malegaon', 20), 
(5, 'Rohan Deshmukh', 'Male', 'Dhule', 22), 
(6, 'Fatima Ansari', 'Female', 'Malegaon', 19), 
(7, 'Aditya Jadhav', 'Male', 'Nashik', 20), 
(8, 'Zoya Khan', 'Female', 'Dhule', 21), 
(9, 'Karan Patil', 'Male', 'Malegaon', 22), 
(10, 'Sana Shaikh', 'Female', 'Nashik', 20), 
(11, 'Imran Ansari', 'Male', 'Malegaon', 23), 
(12, 'Priya More', 'Female', 'Dhule', 19), 
(13, 'Sameer Khan', 'Male', 'Malegaon', 21), 
(14, 'Neha Patil', 'Female', 'Nashik', 20), 
(15, 'Arman Shaikh', 'Male', 'Malegaon', 22), 
(16, 'Pooja Jadhav', 'Female', 'Dhule', 21), 
(17, 'Danish Ansari', 'Male', 'Malegaon', 19), 
(18, 'Riya Deshmukh', 'Female', 'Nashik', 20), 
(19, 'Faizan Khan', 'Male', 'Dhule', 22), 
(20, 'Anjali More', 'Female', 'Malegaon', 21);


-- 7. INSERT 5 COURSE RECORDS 
INSERT INTO Courses VALUES 
(101, 'Python Programming', 6, 8000.00), 
(102, 'Data Analytics', 6, 12000.00), 
(103, 'Web Development', 8, 15000.00), 
(104, 'Graphic Designing', 4, 7000.00), 
(105, 'Digital Marketing', 3, 6000.00);

-- 8. INSERT 15 ENROLLMENT RECORDS 
INSERT INTO Enrollments VALUES
(1, 1, 101, '2026-01-05'), 
(2, 1, 102, '2026-01-10'), 
(3, 2, 103, '2026-01-06'), 
(4, 3, 101, '2026-01-07'), 
(5, 4, 104, '2026-01-08'), 
(6, 5, 105, '2026-01-09'), 
(7, 6, 102, '2026-01-11'), 
(8, 7, 103, '2026-01-12'), 
(9, 7, 101, '2026-01-15'), 
(10, 8, 104, '2026-01-13'), 
(11, 9, 105, '2026-01-14'), 
(12, 10, 101, '2026-01-16'), 
(13, 11, 102, '2026-01-17'), 
(14, 12, 103, '2026-01-18'), 
(15, 13, 105, '2026-01-19');

-- 9. INSERT 8 EMPLOYEE RECORDS 
INSERT INTO Employees VALUES 
(1, 'Ahmed Shaikh', 'Director', NULL), 
(2, 'Imran Khan', 'Academic Manager', 1), 
(3, 'Shoaib Ansari', 'Programming Trainer', 2), 
(4, 'Rizwan Patel', 'Data Analytics Trainer', 2), 
(5, 'Sameer Shaikh', 'Marketing Manager', 1), 
(6, 'Arif Khan', 'Digital Marketing Trainer', 5), 
(7, 'Salman Ansari', 'Counsellor', 2), 
(8, 'Nadeem Shaikh', 'Lab Assistant', 2);
*/

-- SHOW TABLES;
-- DESCRIBE enrollments;

-- 10. DISPLAY ALL TABLE RECORDS 
SELECT * FROM Students; 
SELECT * FROM Courses; 
-- SELECT * FROM Enrollments; 
-- SELECT * FROM Employees;

-- 11. VERIFY TOTAL RECORDS 
-- SELECT COUNT(*) AS Total_Students FROM Students; 
-- SELECT COUNT(*) AS Total_Courses FROM Courses; 
-- SELECT COUNT(*) AS Total_Enrollments FROM Enrollments; 
-- SELECT COUNT(*) AS Total_Employees FROM Employees;

-- 12. INNER JOIN: STUDENTS WITH ENROLLMENT DETAILS  
-- SELECT    
-- 	s.student_id,   
-- 	s.student_name,    
-- 	e.course_id 
-- FROM Students s
-- INNER JOIN Enrollments e
-- 	ON s.student_id = e.student_id;

-- 13. INNER JOIN: STUDENTS WITH COURSE NAMES 
-- SELECT    
-- 	s.student_name,    
-- 	c.course_name,    
-- 	e.enrollment_date 
-- FROM Students s 
-- INNER JOIN Enrollments e    
-- 	ON s.student_id = e.student_id 
-- INNER JOIN Courses c    
-- 	ON e.course_id = c.course_id
-- WHERE student_name="Aarav Patil";

-- 14-Left join All students with their courses
-- SELECT s.student_id, s.student_name, c.course_name 
-- FROM Students s 
-- LEFT JOIN Enrollments AS e    
-- ON 
-- s.student_id = e.student_id 
-- LEFT JOIN Courses AS c    
-- ON 
-- e.course_id = c.course_id;

-- 15. LEFT JOIN: STUDENTS WITHOUT ENROLLMENT 
-- SELECT s.student_id, s.student_name 
-- FROM Students AS s 
-- LEFT JOIN Enrollments AS e    
-- ON 
-- s.student_id = e.student_id 
-- WHERE e.enrollment_id IS NULL;

-- 16. RIGHT JOIN: ALL COURSES WITH ENROLLED STUDENTS 
-- SELECT c.course_id, c.course_name, e.student_id 
-- FROM Enrollments AS e 
-- RIGHT JOIN Courses AS c    
-- ON 
-- e.course_id = c.course_id;

-- 17. RIGHT JOIN: COURSES WITHOUT ENROLLMENTS 
-- SELECT c.course_id, c.course_name 
-- FROM Enrollments AS e 
-- RIGHT JOIN Courses AS c    
-- ON 
-- e.course_id = c.course_id 
-- WHERE 
-- e.enrollment_id IS NULL;

-- 18. CROSS JOIN: EVERY STUDENT-COURSE COMBINATION 
SELECT s.student_name,c.course_name 
FROM Students s 
CROSS JOIN 
Courses c;


