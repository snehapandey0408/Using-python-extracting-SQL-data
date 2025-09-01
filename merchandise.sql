USE merchandise_db;
CREATE TABLE customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(15),
    address TEXT
);
CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    brand_id INT,
    category_id INT,
    price DECIMAL(10,2) NOT NULL,
    stock INT DEFAULT 0
);
CREATE TABLE orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(10,2)
);
CREATE TABLE order_items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT NOT NULL,
    price DECIMAL(10,2) NOT NULL
);

SHOW TABLES;
INSERT INTO customers (name,email,phone,address) VALUES
('Sneha Pandey', 'sneha@example.com', '9876543210', 'Bangalore, India'),
('Rahul Sharma', 'rahul@example.com', '9123456780', 'Delhi, India'),
('Jackson Wang', 'jwang@example.com','6669458392','Beijing,China');

SELECT *FROM customers;

INSERT INTO products ( name, brand_id, category_id, price, stock ) VALUES
('Nike Running Shoes', 1, 2, 3500.00, 50),
('Adidas T-Shirt', 2, 1, 1200.00, 100),
('Puma Hoodie', 3, 1, 2500.00, 60),
('Levi\'s Jeans', 4, 1, 3000.00, 80),
('Zara Handbag', 5, 3, 4500.00, 30);

SELECT *FROM products;
INSERT INTO orders (customer_id, total) VALUES (1, 6700.00),
(2,7700),(7,45000);
SELECT *FROM orders;

INSERT INTO order_items (order_id, product_id, quantity, price) VALUES
('1','1','34','3500'),
('2','2','26','1200'),
('3','3','54','3000');

SELECT *FROM order_items;









