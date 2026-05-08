## 📌 Project Overview

This project demonstrates how to use Python and PyMySQL to read structured data from `.txt` and `.json` files, encapsulate them into Python objects, and insert the data into a MySQL database using DBeaver.

The project focuses on:

- Building MySQL database connections
- Executing SQL statements with PyMySQL
- Object-oriented data encapsulation
- Reading and processing text/JSON files
- Writing structured data into MySQL tables

---

## 📂 Project Structure

```bash
├── execute_non-query_SQL.py
├── execute_SQL_query.py
├── insert.py
├── data_define.py
├── file_define.py
├── main.py
├── sales_data_01.2011.txt
└── sales_data_JSON_02.2011.txt
```

---

## ⚙️ Technologies Used

- Python
- PyMySQL
- MySQL
- DBeaver
- Object-Oriented Programming (OOP)

---

## 🧠 Learning Objectives

### Basic SQL Operations

- Execute non-query SQL statements
- Execute query SQL statements
- INSERT data into MySQL

### Database Connection

Understand the difference between:

- `conn` → manages database connection/session
- `cursor` → executes SQL statements

### File Processing

- Read `.txt` files
- Read `.json` files
- Convert raw data into Python objects

### OOP Practice

- Parent and child classes
- Data encapsulation
- Constructor methods
- `__str__()` magic method

---

## 🗄️ Database Schema

```sql
CREATE DATABASE py_sql charset utf8;

USE py_sql;

CREATE TABLE orders(
    order_date DATE,
    order_id VARCHAR(255),
    money INT,
    province VARCHAR(10)
);
```

---

## 🚀 Workflow

```text
Read Data
    ↓
Encapsulate into Record Objects
    ↓
Establish MySQL Connection
    ↓
Execute INSERT Statements
    ↓
Write Data into Database
```

---

## 🎯 Summary

This small project helped practice:

- Python + MySQL integration
- File parsing
- SQL execution
- Object-oriented programming
- Data engineering fundamentals