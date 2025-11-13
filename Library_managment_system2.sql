CREATE TABLE book_transactions (
    book_id VARCHAR(10),
    member_id VARCHAR(10),
    issue_date DATE,
    return_date DATE,
    status ENUM('Issued', 'Returned')
);
CREATE TABLE members (
    member_id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    class VARCHAR(20)
);
CREATE TABLE book_transactions (
    book_id VARCHAR(10),
    member_id VARCHAR(10),
    issue_date DATE,
    return_date DATE,
    status ENUM('Issued', 'Returned')
);

-- Insert 20 transactions for all members
INSERT INTO book_transactions (book_id, member_id, issue_date, return_date, status) VALUES
('B1', 'M1', '2025-11-01', NULL, 'Issued'),
('B2', 'M2', '2025-11-02', '2025-11-10', 'Returned'),
('B3', 'M3', '2025-11-03', NULL, 'Issued'),
('B4', 'M4', '2025-11-04', '2025-11-11', 'Returned'),
('B5', 'M5', '2025-11-05', NULL, 'Issued'),
('B6', 'M6', '2025-11-06', '2025-11-13', 'Returned'),
('B7', 'M7', '2025-11-07', NULL, 'Issued'),
('B8', 'M8', '2025-11-08', '2025-11-14', 'Returned'),
('B9', 'M9', '2025-11-09', NULL, 'Issued'),
('B10', 'M10', '2025-11-10', '2025-11-16', 'Returned'),
('B11', 'M11', '2025-11-11', NULL, 'Issued'),
('B12', 'M12', '2025-11-12', '2025-11-18', 'Returned'),
('B13', 'M13', '2025-11-13', NULL, 'Issued'),
('B14', 'M14', '2025-11-14', '2025-11-19', 'Returned'),
('B15', 'M15', '2025-11-15', NULL, 'Issued'),
('B16', 'M16', '2025-11-16', '2025-11-20', 'Returned'),
('B17', 'M17', '2025-11-17', NULL, 'Issued'),
('B18', 'M18', '2025-11-18', '2025-11-22', 'Returned'),
('B19', 'M19', '2025-11-19', NULL, 'Issued'),
('B20', 'M20', '2025-11-20', '2025-11-25', 'Returned');

-- Insert multiple Class 12 members
INSERT INTO members (member_id, name, class) VALUES
('M1', 'Riya Sharma', '12'),
('M2', 'Arjun Mehta', '12'),
('M3', 'Sanya Kapoor', '12'),
('M4', 'Rahul Verma', '12'),
('M5', 'Simran Kaur', '12'),
('M6', 'Aditya Singh', '12'),
('M7', 'Neha Joshi', '12'),
('M8', 'Vikram Chauhan', '12'),
('M9', 'Priya Nair', '12'),
('M10', 'Karan Malhotra', '12'),
('M11', 'Ishita Gupta', '12'),
('M12', 'Aman Khan', '12'),
('M13', 'Sneha Patel', '12'),
('M14', 'Rohit Deshmukh', '12'),
('M15', 'Tanya Roy', '12'),
('M16', 'Deepak Yadav', '12'),
('M17', 'Shreya Iyer', '12'),
('M18', 'Ankit Sharma', '12'),
('M19', 'Meera Sethi', '12'),
('M20', 'Harsh Chauhan', '12');
