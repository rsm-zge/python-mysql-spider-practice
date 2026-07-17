CREATE DATABASE IF NOT EXISTS douban_db DEFAULT CHARSET utf8mb4;
USE douban_db;
SHOW TABLES;

CREATE TABLE IF NOT EXISTS douban_top_movies (
    id INT AUTO_INCREMENT PRIMARY KEY,
    movie_rank INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    rating DECIMAL(3,1),
    vote_count INT,
    quote VARCHAR(500),
    movie_year INT,
    country VARCHAR(255),
    genres VARCHAR(255),
    director VARCHAR(255),
    detail_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DESC douban_top_movies;

USE douban_db;

SHOW TABLES;

DESC douban_top_movies;
SELECT COUNT(*) FROM douban_top_movies;
SELECT * FROM douban_top_movies
ORDER BY movie_rank
LIMIT 10;