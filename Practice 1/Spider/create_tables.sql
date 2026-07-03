CREATE DATABASE IF NOT EXISTS spider_db;

USE spider_db;

CREATE TABLE IF NOT EXISTS baidu_hot_search (
    id INT AUTO_INCREMENT PRIMARY KEY,
    rank_no INT NOT NULL,
    keyword VARCHAR(255) NOT NULL,
    hot_score INT,
    source VARCHAR(50),
    crawl_time DATETIME
);