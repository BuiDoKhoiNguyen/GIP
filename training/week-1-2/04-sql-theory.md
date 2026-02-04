# SQL Cơ Bản - Lý Thuyết

## 1. SQL là gì?

SQL (Structured Query Language) là ngôn ngữ chuẩn để:

- Truy vấn dữ liệu từ database
- Thêm, sửa, xóa dữ liệu
- Tạo và quản lý cấu trúc database

## 2. Các loại SQL Commands

| Loại    | Mô tả                        | Commands                       |
| ------- | ---------------------------- | ------------------------------ |
| **DDL** | Data Definition Language     | CREATE, ALTER, DROP, TRUNCATE  |
| **DML** | Data Manipulation Language   | SELECT, INSERT, UPDATE, DELETE |
| **DCL** | Data Control Language        | GRANT, REVOKE                  |
| **TCL** | Transaction Control Language | COMMIT, ROLLBACK, SAVEPOINT    |

## 3. SELECT - Truy vấn dữ liệu

### Cơ bản

```sql
-- Lấy tất cả columns
SELECT * FROM users;

-- Lấy columns cụ thể
SELECT id, username, email FROM users;

-- Alias cho columns
SELECT username AS name, email AS contact FROM users;

-- Loại bỏ trùng lặp
SELECT DISTINCT city FROM users;
```

### WHERE - Điều kiện

```sql
-- So sánh
SELECT * FROM users WHERE age > 18;
SELECT * FROM users WHERE status = 'active';

-- Multiple conditions
SELECT * FROM products
WHERE price > 100 AND category = 'electronics';

SELECT * FROM products
WHERE category = 'books' OR category = 'music';

-- NOT
SELECT * FROM users WHERE NOT status = 'banned';

-- IN
SELECT * FROM products
WHERE category IN ('electronics', 'computers', 'phones');

-- BETWEEN
SELECT * FROM products
WHERE price BETWEEN 100 AND 500;

-- LIKE (pattern matching)
SELECT * FROM users WHERE email LIKE '%@gmail.com';  -- Kết thúc bằng
SELECT * FROM users WHERE name LIKE 'John%';          -- Bắt đầu bằng
SELECT * FROM users WHERE name LIKE '%son%';          -- Chứa

-- IS NULL / IS NOT NULL
SELECT * FROM users WHERE phone IS NULL;
SELECT * FROM users WHERE email IS NOT NULL;
```

### ORDER BY - Sắp xếp

```sql
-- Ascending (mặc định)
SELECT * FROM products ORDER BY price ASC;

-- Descending
SELECT * FROM products ORDER BY created_at DESC;

-- Multiple columns
SELECT * FROM users ORDER BY city ASC, name DESC;
```

### LIMIT / OFFSET - Phân trang

```sql
-- Lấy 10 records đầu
SELECT * FROM products LIMIT 10;

-- Skip 20, lấy 10 tiếp theo
SELECT * FROM products LIMIT 10 OFFSET 20;

-- PostgreSQL syntax
SELECT * FROM products LIMIT 10 OFFSET 20;

-- MySQL syntax
SELECT * FROM products LIMIT 20, 10;
```

## 4. INSERT - Thêm dữ liệu

```sql
-- Insert một row
INSERT INTO users (username, email, password)
VALUES ('john_doe', 'john@example.com', 'hashed_password');

-- Insert nhiều rows
INSERT INTO users (username, email, password)
VALUES
    ('alice', 'alice@example.com', 'pass1'),
    ('bob', 'bob@example.com', 'pass2'),
    ('charlie', 'charlie@example.com', 'pass3');

-- Insert từ SELECT
INSERT INTO archived_users (id, username, email)
SELECT id, username, email FROM users WHERE status = 'inactive';
```

## 5. UPDATE - Cập nhật dữ liệu

```sql
-- Update một column
UPDATE users SET status = 'active' WHERE id = 1;

-- Update nhiều columns
UPDATE users
SET email = 'new@example.com', updated_at = NOW()
WHERE id = 1;

-- Update với điều kiện
UPDATE products SET price = price * 0.9
WHERE category = 'clearance';

-- ⚠️ CẢNH BÁO: Không có WHERE sẽ update TẤT CẢ records!
-- UPDATE users SET status = 'inactive';  -- Nguy hiểm!
```

## 6. DELETE - Xóa dữ liệu

```sql
-- Delete với điều kiện
DELETE FROM users WHERE id = 1;

-- Delete nhiều rows
DELETE FROM sessions WHERE expired_at < NOW();

-- ⚠️ CẢNH BÁO: Không có WHERE sẽ xóa TẤT CẢ records!
-- DELETE FROM users;  -- Nguy hiểm!

-- Truncate (xóa tất cả, nhanh hơn DELETE)
TRUNCATE TABLE temp_data;
```

## 7. JOINs - Kết hợp bảng

### Ví dụ với 2 bảng

```
users:          orders:
| id | name |   | id | user_id | total |
|----|------|   |----|---------|-------|
| 1  | John |   | 1  | 1       | 100   |
| 2  | Jane |   | 2  | 1       | 200   |
| 3  | Bob  |   | 3  | 2       | 150   |
```

### INNER JOIN

Chỉ lấy records có match ở cả 2 bảng

```sql
SELECT users.name, orders.total
FROM users
INNER JOIN orders ON users.id = orders.user_id;

-- Result:
-- | name | total |
-- | John | 100   |
-- | John | 200   |
-- | Jane | 150   |
```

### LEFT JOIN

Lấy tất cả từ bảng trái, NULL nếu không match

```sql
SELECT users.name, orders.total
FROM users
LEFT JOIN orders ON users.id = orders.user_id;

-- Result:
-- | name | total |
-- | John | 100   |
-- | John | 200   |
-- | Jane | 150   |
-- | Bob  | NULL  |
```

### RIGHT JOIN

Lấy tất cả từ bảng phải, NULL nếu không match

```sql
SELECT users.name, orders.total
FROM users
RIGHT JOIN orders ON users.id = orders.user_id;
```

### FULL OUTER JOIN

Lấy tất cả từ cả 2 bảng

```sql
SELECT users.name, orders.total
FROM users
FULL OUTER JOIN orders ON users.id = orders.user_id;
```

### Multiple JOINs

```sql
SELECT
    u.username,
    o.id AS order_id,
    p.name AS product_name
FROM users u
JOIN orders o ON u.id = o.user_id
JOIN order_items oi ON o.id = oi.order_id
JOIN products p ON oi.product_id = p.id
WHERE u.id = 1;
```

## 8. Aggregate Functions

```sql
-- COUNT
SELECT COUNT(*) FROM users;
SELECT COUNT(DISTINCT city) FROM users;

-- SUM
SELECT SUM(total) FROM orders WHERE user_id = 1;

-- AVG
SELECT AVG(price) FROM products;

-- MIN / MAX
SELECT MIN(price), MAX(price) FROM products;

-- Kết hợp
SELECT
    COUNT(*) AS total_orders,
    SUM(total) AS revenue,
    AVG(total) AS avg_order
FROM orders;
```

## 9. GROUP BY

```sql
-- Đếm users theo city
SELECT city, COUNT(*) AS user_count
FROM users
GROUP BY city;

-- Tổng doanh thu theo user
SELECT user_id, SUM(total) AS total_spent
FROM orders
GROUP BY user_id;

-- HAVING (WHERE cho aggregated data)
SELECT user_id, SUM(total) AS total_spent
FROM orders
GROUP BY user_id
HAVING SUM(total) > 1000;

-- ORDER BY với GROUP BY
SELECT category, COUNT(*) AS product_count
FROM products
GROUP BY category
ORDER BY product_count DESC;
```

## 10. Subqueries

```sql
-- Subquery trong WHERE
SELECT * FROM users
WHERE id IN (SELECT user_id FROM orders WHERE total > 1000);

-- Subquery trong FROM
SELECT avg_order.user_id, avg_order.average
FROM (
    SELECT user_id, AVG(total) AS average
    FROM orders
    GROUP BY user_id
) AS avg_order
WHERE avg_order.average > 500;

-- Correlated subquery
SELECT * FROM products p
WHERE price > (
    SELECT AVG(price) FROM products
    WHERE category = p.category
);
```

## 11. DDL - Data Definition Language

### CREATE TABLE

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    total DECIMAL(10, 2) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### ALTER TABLE

```sql
-- Thêm column
ALTER TABLE users ADD COLUMN phone VARCHAR(20);

-- Xóa column
ALTER TABLE users DROP COLUMN phone;

-- Rename column
ALTER TABLE users RENAME COLUMN name TO full_name;

-- Change data type
ALTER TABLE users ALTER COLUMN age TYPE INTEGER;

-- Add constraint
ALTER TABLE users ADD CONSTRAINT unique_email UNIQUE (email);

-- Add foreign key
ALTER TABLE orders ADD CONSTRAINT fk_user
    FOREIGN KEY (user_id) REFERENCES users(id);
```

### DROP

```sql
DROP TABLE temp_data;
DROP TABLE IF EXISTS temp_data;

-- Cascade (xóa cả dependencies)
DROP TABLE users CASCADE;
```

## 12. Indexes

```sql
-- Tạo index
CREATE INDEX idx_users_email ON users(email);

-- Unique index
CREATE UNIQUE INDEX idx_users_username ON users(username);

-- Composite index
CREATE INDEX idx_orders_user_date ON orders(user_id, created_at);

-- Xóa index
DROP INDEX idx_users_email;
```

## 13. Transactions

```sql
-- Begin transaction
BEGIN;

-- Các operations
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;

-- Commit nếu thành công
COMMIT;

-- Rollback nếu lỗi
ROLLBACK;

-- Savepoint
BEGIN;
UPDATE users SET status = 'active' WHERE id = 1;
SAVEPOINT sp1;
UPDATE users SET status = 'inactive' WHERE id = 2;
ROLLBACK TO sp1;  -- Undo chỉ operation sau savepoint
COMMIT;
```

## 14. Best Practices

1. **Luôn dùng WHERE với UPDATE/DELETE**
2. **Dùng parameterized queries** để tránh SQL injection
3. **Index các columns thường tìm kiếm**
4. **Normalize database** để tránh redundancy
5. **Sử dụng transactions** cho multiple operations
6. **Backup database** regularly

## Tài liệu tham khảo

- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [MySQL Documentation](https://dev.mysql.com/doc/)
- [W3Schools SQL Tutorial](https://www.w3schools.com/sql/)
