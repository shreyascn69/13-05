# -- Create Database
# CREATE DATABASE CollegeDB;

# -- Use Database
# USE CollegeDB;

# -- Create Student Table
# CREATE TABLE Students (
#     student_id INT PRIMARY KEY,
#     name VARCHAR(50),
#     age INT,
#     department VARCHAR(50),
#     marks INT
# );

# -- Insert Records
# INSERT INTO Students VALUES (1, 'Rahul', 20, 'CSE', 85);
# INSERT INTO Students VALUES (2, 'Sneha', 21, 'ECE', 78);
# INSERT INTO Students VALUES (3, 'Arjun', 22, 'MECH', 90);
# INSERT INTO Students VALUES (4, 'Priya', 20, 'CSE', 88);
# INSERT INTO Students VALUES (5, 'Kiran', 23, 'EEE', 70);

# -- View All Data
# SELECT * FROM Students;

# -- View Specific Columns
# SELECT name, department FROM Students;

# -- Students with Marks Greater Than 80
# SELECT * FROM Students
# WHERE marks > 80;

# -- Update Record
# UPDATE Students
# SET marks = 95
# WHERE student_id = 3;

# -- Delete Record
# DELETE FROM Students
# WHERE student_id = 5;

# -- Add New Column
# ALTER TABLE Students
# ADD email VARCHAR(100);

# -- Rename Table
# ALTER TABLE Students
# RENAME TO CollegeStudents;

# -- Display Final Table
# SELECT * FROM CollegeStudents;