CREATE DATABASE classroom_management;
USE classroom_management;
SHOW DATABASES;
SELECT DATABASE();
CREATE TABLE users(

	user_id INT AUTO_INCREMENT PRIMARY KEY,
	username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('student', 'teacher')NOT NULL,
    created_at TIMESTAMP DEFAULT current_timestamp
);
show tables;
INSERT INTO users (username, password_hash, role)
VALUES
('student01', 'scrypt:32768:8:1$qMUGiLwZ4MK0dYnk$e8911ded031963348f9e00b7893c953dc704fb40f491bcdf5fd7696b9db558ab344b2d16db5ce2e6df6d3c71f09e37d82f718a6c74a1ba3fb2385457f9ba2334', 'student'),

('teacher01', 'scrypt:32768:8:1$tai3WwkdBKwGG6St$b27ae96c7f2d22e3d3c84cba004b3461ca67d985d9cbfdd093a49a8616e7de8d274fd09a3874298d364e7ad4f7b52f30f536dfd057b23a8bdc192e5b31b482d7', 'teacher');
SELECT user_id, username, role, created_at
FROM users;