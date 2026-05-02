CREATE DATABASE logsystem;

USE logsystem;

CREATE TABLE logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    log_date VARCHAR(50),
    log_level VARCHAR(20),
    message TEXT
);