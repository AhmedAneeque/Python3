-- AGGREGATIONS 
-- MAX,MIN,COUNT,AVG AND SUM AND GROUP BY 
USE elearning;

-- SELECT COUNT(*) AS Total_Students FROM Students; 
-- SELECT COUNT(*) AS Total_Courses FROM Courses; 
-- SELECT COUNT(*) AS Total_Enrollments FROM Enrollments; 
-- SELECT COUNT(*) AS Total_Employees FROM Employees;

SELECT * FROM COURSES;
SELECT * FROM Students;
-- SELECT * FROM Enrollments;

-- SELECT MAX(age) AS eldest_student ,MIN(age) AS Youngest_Student , ROUND(AVG(age),2) AS avg_student
-- FROM students;

-- SELECT MAX(course_fee) AS Highest_fee FROM Courses;
-- SELECT MIN(course_fee) AS Lowest_fee FROM Courses;

-- SELECT city,COUNT(*) AS total FROM students
-- GROUP BY city;

-- SELECT gender,COUNT(*) AS total_student,AVG(age) AS avg_age
-- FROM students
-- GROUP BY gender;

-- SELECT MAX(duration_months) AS Highest_duration, MIN(duration_months) AS Lowest_duration
-- FROM Courses;

-- SELECT SUM(duration_months) AS sum_duration FROM courses;

-- SELECT
--     course_name,
--     SUM(duration_months) AS check_duration
-- FROM Courses
-- WHERE course_name = 'Python Programming'
-- GROUP BY course_name;

-- SELECT course_fee FROM Courses
-- ORDER BY course_fee DESC;

-- SELECT course_fee FROM Courses
-- ORDER BY course_fee DESC LIMIT 3;

-- SELECT * FROM students
-- WHERE gender="Male";

SELECT course_name,duration_months, course_fee FROM Courses
WHERE duration_months>=6 ORDER BY course_fee ASC;

SELECT course_name,duration_months, course_fee FROM Courses
WHERE course_fee>=8000 ORDER BY course_fee ASC;

SELECT * FROM Courses
WHERE course_fee>=8000 ORDER BY course_fee ASC;