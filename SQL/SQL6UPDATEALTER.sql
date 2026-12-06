-- UPDATE-UPDAET ANY VALUES AND ALTER-DELETE OR ADD ANY COLUMNS

/*
CREATE TABLE IF NOT EXISTS school;

CREATE TABLE IF NOT EXISTS Students(
roll SMALLINT PRIMARY KEY AUTO_INCREMENT,
student_name VARCHAR(50) NOT NULL,
gender VARCHAR(7) CHECK (gender IN ('Male','Female')),
marks INT NOT NULL
);
SHOW TABLES;
INSERT INTO Students(student_name,gender,marks) VALUES ("Ali","Male",450),
("Ahmed","Male",420),
("Sana","Female",470),
("Zeba","Female",550),
("Rahul","Male",370);
*/
SHOW DATABASES; 
USE school;
-- Update
/*
UPDATE Students
SET student_name='Raju'
WHERE roll=5;

UPDATE Students
SET marks=marks+5
WHERE gender='Male';

-- Alter
ALTER TABLE Students
ADD COLUMN city VARCHAR(20) DEFAULT 'Malegaon';

ALTER TABLE Students
ADD COLUMN class VARCHAR(20) DEFAULT 'X' AFTER student_name;

ALTER TABLE Students
ADD COLUMN seat_no VARCHAR(20) FIRST;

ALTER TABLE students
DROP COLUMN seat_no;
*/
SELECT * FROM Students;
