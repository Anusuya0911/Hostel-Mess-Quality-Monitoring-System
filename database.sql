CREATE DATABASE mess_monitor;
USE mess_monitor;

CREATE TABLE users(
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    password VARCHAR(100)
);

CREATE TABLE menu(
    id INT AUTO_INCREMENT PRIMARY KEY,
    breakfast VARCHAR(200),
    lunch VARCHAR(200),
    dinner VARCHAR(200),
    menu_date DATE
);
CREATE TABLE feedback(
   id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    rating INT,
    comment TEXT,
    feedback_date DATE
);

CREATE TABLE complaints(
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    complaint TEXT,
    status VARCHAR(50)
);