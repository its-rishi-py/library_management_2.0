CREATE DATABASE IF NOT EXISTS library_management;

USE library_management;

-- =====================================================
-- USERS (Login / Librarian Accounts)
-- =====================================================

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'LIBRARIAN',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- BOOKS (Central Library)
-- =====================================================

CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    shelf_code VARCHAR(10) NOT NULL,
    author VARCHAR(100),
    category VARCHAR(50) NOT NULL,
    published_date DATE,
    arrival_date DATE NOT NULL,
    status ENUM(
        'AVAILABLE',
        'ISSUED',
        'READING'
    ) DEFAULT 'AVAILABLE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- MEMBERS (Membership Portal)
-- =====================================================

CREATE TABLE members (
    member_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(15) UNIQUE NOT NULL,
    age INT,
    gender ENUM('M','F','O'),
    email VARCHAR(100),
    card_issue_date DATE NOT NULL,
    card_expiry_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- TRANSACTIONS
-- (Books Issued + Books Returned)
-- =====================================================

CREATE TABLE transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,

    book_id INT NOT NULL,
    member_id INT NOT NULL,

    issue_date DATE NOT NULL,
    due_date DATE NOT NULL,
    return_date DATE NULL,

    status ENUM(
        'ISSUED',
        'RETURNED'
    ) DEFAULT 'ISSUED',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_transaction_book
        FOREIGN KEY (book_id)
        REFERENCES books(book_id),

    CONSTRAINT fk_transaction_member
        FOREIGN KEY (member_id)
        REFERENCES members(member_id)
);

-- =====================================================
-- READING IN LIBRARY
-- =====================================================

CREATE TABLE reading_sessions (
    session_id INT AUTO_INCREMENT PRIMARY KEY,

    book_id INT NOT NULL,
    member_id INT NOT NULL,

    start_time DATETIME NOT NULL,
    end_time DATETIME,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_reading_book
        FOREIGN KEY (book_id)
        REFERENCES books(book_id),

    CONSTRAINT fk_reading_member
        FOREIGN KEY (member_id)
        REFERENCES members(member_id)
);

-- =====================================================
-- FINES
-- =====================================================

CREATE TABLE fines (
    fine_id INT AUTO_INCREMENT PRIMARY KEY,

    member_id INT NOT NULL,
    book_id INT NOT NULL,

    amount DECIMAL(10,2) NOT NULL,

    reason ENUM(
        'LOST',
        'DAMAGED',
        'LATE_RETURN'
    ) NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_fine_member
        FOREIGN KEY (member_id)
        REFERENCES members(member_id),

    CONSTRAINT fk_fine_book
        FOREIGN KEY (book_id)
        REFERENCES books(book_id)
);