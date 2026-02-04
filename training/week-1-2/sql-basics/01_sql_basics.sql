-- ============================================
-- SQL Basics - Các câu lệnh SQL cơ bản
-- ============================================

-- Giả sử chúng ta có database với các bảng:
-- users, orders, products, order_items

-- ============================================
-- 1. CREATE TABLE - Tạo bảng
-- ============================================

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    category VARCHAR(50),
    stock_quantity INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    total_amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- ============================================
-- 2. INSERT - Thêm dữ liệu
-- ============================================

-- Insert một row
INSERT INTO users (username, email, password_hash)
VALUES ('john_doe', 'john@example.com', 'hashed_password_here');

-- Insert nhiều rows
INSERT INTO products (name, description, price, category) VALUES
    ('Laptop Dell', 'Laptop Dell XPS 15', 25000000, 'electronics'),
    ('iPhone 15', 'Apple iPhone 15 Pro', 30000000, 'phones'),
    ('Python Book', 'Learn Python Programming', 500000, 'books');


-- ============================================
-- 3. SELECT - Truy vấn dữ liệu
-- ============================================

-- Lấy tất cả
SELECT * FROM users;

-- Lấy columns cụ thể
SELECT id, username, email FROM users;

-- Với điều kiện WHERE
SELECT * FROM users WHERE is_active = true;

-- Pattern matching với LIKE
SELECT * FROM users WHERE email LIKE '%@gmail.com';

-- Multiple conditions
SELECT * FROM products
WHERE category = 'electronics' AND price > 10000000;

-- IN operator
SELECT * FROM products
WHERE category IN ('electronics', 'phones');

-- BETWEEN
SELECT * FROM products
WHERE price BETWEEN 1000000 AND 20000000;

-- ORDER BY
SELECT * FROM products ORDER BY price DESC;

-- LIMIT và OFFSET (phân trang)
SELECT * FROM products
ORDER BY created_at DESC
LIMIT 10 OFFSET 0;  -- Trang 1

SELECT * FROM products
ORDER BY created_at DESC
LIMIT 10 OFFSET 10;  -- Trang 2


-- ============================================
-- 4. UPDATE - Cập nhật dữ liệu
-- ============================================

-- Update một field
UPDATE users SET is_active = false WHERE id = 1;

-- Update nhiều fields
UPDATE products
SET price = 28000000, stock_quantity = 50
WHERE name = 'Laptop Dell';


-- ============================================
-- 5. DELETE - Xóa dữ liệu
-- ============================================

-- Delete với điều kiện
DELETE FROM users WHERE id = 1;

-- Delete tất cả inactive users
DELETE FROM users WHERE is_active = false;


-- ============================================
-- 6. JOIN - Kết hợp bảng
-- ============================================

-- INNER JOIN
SELECT
    u.username,
    o.id AS order_id,
    o.total_amount,
    o.status
FROM users u
INNER JOIN orders o ON u.id = o.user_id;

-- LEFT JOIN (lấy tất cả users, kể cả không có orders)
SELECT
    u.username,
    COUNT(o.id) AS order_count,
    COALESCE(SUM(o.total_amount), 0) AS total_spent
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.username;


-- ============================================
-- 7. Aggregate Functions
-- ============================================

-- COUNT
SELECT COUNT(*) AS total_users FROM users;

-- SUM
SELECT SUM(total_amount) AS total_revenue FROM orders;

-- AVG
SELECT AVG(price) AS average_price FROM products;

-- MIN, MAX
SELECT
    MIN(price) AS cheapest,
    MAX(price) AS most_expensive
FROM products;


-- ============================================
-- 8. GROUP BY
-- ============================================

-- Đếm sản phẩm theo category
SELECT
    category,
    COUNT(*) AS product_count,
    AVG(price) AS avg_price
FROM products
GROUP BY category;

-- HAVING (điều kiện cho aggregated data)
SELECT
    category,
    COUNT(*) AS product_count
FROM products
GROUP BY category
HAVING COUNT(*) > 5;


-- ============================================
-- 9. Subqueries
-- ============================================

-- Subquery trong WHERE
SELECT * FROM users
WHERE id IN (
    SELECT user_id FROM orders WHERE total_amount > 1000000
);

-- Products với giá cao hơn trung bình
SELECT * FROM products
WHERE price > (SELECT AVG(price) FROM products);


-- ============================================
-- 10. Indexes
-- ============================================

-- Tạo index cho tìm kiếm nhanh hơn
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_orders_user_id ON orders(user_id);


-- ============================================
-- 11. Transactions
-- ============================================

-- Bắt đầu transaction
BEGIN;

-- Thực hiện nhiều operations
UPDATE users SET is_active = true WHERE id = 1;
INSERT INTO orders (user_id, total_amount) VALUES (1, 500000);

-- Commit nếu thành công
COMMIT;

-- Hoặc rollback nếu có lỗi
-- ROLLBACK;
