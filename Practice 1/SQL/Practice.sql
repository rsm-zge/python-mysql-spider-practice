CREATE DATABASE internship_project;
USE internship_project;

CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_no VARCHAR(20) NOT NULL UNIQUE,
    name VARCHAR(50) NOT NULL,
    gender VARCHAR(10),
    age INT,
    height_cm DECIMAL(5,1),
    major VARCHAR(100),
    email VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

SHOW TABLES;
DESCRIBE students;

INSERT INTO students 
(student_no, name, gender, age, height_cm, major, email)
VALUES
('S0001', '张三', 'Male', 20, 175.5, 'Business Analytics', 'zhangsan@example.com');

SELECT * FROM students;

DELETE FROM students;
ALTER TABLE students AUTO_INCREMENT = 1;

TRUNCATE TABLE students;
SELECT * FROM students;
SELECT COUNT(*) FROM students;

USE internship_project;
TRUNCATE TABLE students;
SELECT COUNT(*) FROM students;

SELECT student_no, name, height_cm
FROM students;

SELECT *
FROM students
WHERE height_cm > 175;

SELECT *
FROM students
WHERE age BETWEEN 20 AND 23;

SELECT *
FROM students
WHERE major = 'Business Analytics';

SELECT student_no, name, height_cm
FROM students
ORDER BY height_cm DESC
LIMIT 10;

SELECT COUNT(*) AS total_students
FROM students;

SELECT AVG(height_cm) AS avg_height
FROM students;

SELECT gender, COUNT(*) AS student_count
FROM students
GROUP BY gender;

SELECT major, COUNT(*) AS student_count
FROM students
GROUP BY major
ORDER BY student_count DESC;

SELECT major, AVG(height_cm) AS avg_height
FROM students
GROUP BY major
ORDER BY avg_height DESC;

UPDATE students
SET height_cm = 180.0
WHERE student_no = 'S0001';

SELECT *
FROM students
WHERE student_no = 'S0001';

SELECT *
FROM students
WHERE student_no = 'S0100';

DELETE FROM students
WHERE student_no = 'S0100';

SELECT *
FROM students
WHERE student_no = 'S0100';

SELECT COUNT(*) AS total_students
FROM students;