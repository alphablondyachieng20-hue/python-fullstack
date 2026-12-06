CREATE DATABASE my_app_db;
\c my_app_db;

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50),
    email VARCHAR(100)
);

INSERT INTO users (username, email) VALUES 
('alex', 'alex@email.com'),
('sarah', 'sarah@email.com');

SELECT * FROM users;
