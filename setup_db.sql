CREATE DATABASE IF NOT EXISTS finance_db;
USE finance_db;

CREATE TABLE IF NOT EXISTS transactions (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    type        ENUM('income','expense') NOT NULL,
    category    VARCHAR(50) NOT NULL,
    amount      DECIMAL(10,2) NOT NULL,
    description VARCHAR(200),
    date        DATE NOT NULL,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Sample data
INSERT INTO transactions (type, category, amount, description, date) VALUES
('income',  'Salary',        25000.00, 'Monthly salary',          '2026-06-01'),
('income',  'Freelance',      5000.00, 'Web design project',      '2026-06-05'),
('expense', 'Food',            800.00, 'Grocery shopping',        '2026-06-02'),
('expense', 'Transport',       300.00, 'Bus and auto fare',       '2026-06-03'),
('expense', 'Shopping',       1200.00, 'Clothes and accessories', '2026-06-04'),
('expense', 'Entertainment',   500.00, 'Movies and outing',       '2026-06-06'),
('expense', 'Health',          400.00, 'Medicine and checkup',    '2026-06-07'),
('expense', 'Education',       600.00, 'Online course',           '2026-06-08'),
('income',  'Salary',        25000.00, 'Monthly salary',          '2026-05-01'),
('expense', 'Rent',           8000.00, 'Monthly rent',            '2026-05-02'),
('expense', 'Utilities',       700.00, 'Electricity and water',   '2026-05-03'),
('expense', 'Food',           1500.00, 'Restaurant and groceries','2026-05-10'),
('income',  'Gift',           2000.00, 'Birthday gift money',     '2026-05-15'),
('expense', 'Transport',       450.00, 'Petrol',                  '2026-05-20'),
('income',  'Salary',        25000.00, 'Monthly salary',          '2026-04-01'),
('expense', 'Rent',           8000.00, 'Monthly rent',            '2026-04-02'),
('expense', 'Food',           1200.00, 'Groceries',               '2026-04-05'),
('expense', 'Shopping',       2000.00, 'Festival shopping',       '2026-04-10');
