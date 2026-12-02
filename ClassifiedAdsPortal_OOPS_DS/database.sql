CREATE DATABASE IF NOT EXISTS classified_ads;
USE classified_ads;
CREATE TABLE IF NOT EXISTS users (
 user_id INT AUTO_INCREMENT PRIMARY KEY,
 name VARCHAR(100) NOT NULL,
 email VARCHAR(150) NOT NULL UNIQUE,
 password_hash VARCHAR(255) NOT NULL,
 role ENUM('user','admin') NOT NULL DEFAULT 'user',
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS categories (
 category_id INT AUTO_INCREMENT PRIMARY KEY,
 name VARCHAR(80) NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS advertisements (
 ad_id INT AUTO_INCREMENT PRIMARY KEY,
 advertiser_id INT NOT NULL,
 category_id INT NOT NULL,
 title VARCHAR(150) NOT NULL,
 description TEXT NOT NULL,
 price DECIMAL(12,2) NOT NULL DEFAULT 0,
 location VARCHAR(150) NOT NULL,
 contact VARCHAR(100) NOT NULL,
 image_url VARCHAR(500),
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(advertiser_id) REFERENCES users(user_id) ON DELETE CASCADE,
 FOREIGN KEY(category_id) REFERENCES categories(category_id)
);
INSERT IGNORE INTO categories(name) VALUES
('Electronics'),('Vehicles'),('Furniture'),('Books'),('Home & Garden'),('Fashion'),('Services'),('Other');
-- After registering, make your account admin if needed:
-- UPDATE users SET role='admin' WHERE email='your-email@example.com';
