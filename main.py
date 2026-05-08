"""
Comprehensive exercise combines with the connection Pymysql and Python.

Summary:
1.Construct a schema in DBeaver (PYMYSQL)
2.read data —> encapsulate data objects —> establish database connections —> write data to the database
"""

# SQL from DBeaver <localhost> Script
"""
1.Construct a schema in DBeaver (PYMYSQL)
# Create a database
CREATE DATABASE py_sql charset utf8;

# Be clear which database is used
USE py_sql;

# Create a table 
CREATE TABLE orders(
 order_date DATE,
 order_id VARCHAR(255),
 money INT,
 province VARCHAR(10)
);
"""

# Local Python Codes
from file_define import FileReader, TextFileReader, JsonFileReader
from data_define import Record
from pymysql import Connection

text_file_reader = TextFileReader("/Users/serafinayu/PycharmProjects/sql/sales_data_01.2011.txt")
json_file_reader = JsonFileReader("/Users/serafinayu/PycharmProjects/sql/sales_data_JASON_02.2011.txt")

jan_data: list[Record] = text_file_reader.read_data()
feb_data: list[Record] = json_file_reader.read_data()
all_data: list[Record] = jan_data + feb_data
print(all_data)

# Build a MySQL connection object
conn = Connection(
    host = 'localhost',
    port = 3306,
    user = 'root',
    password = '<PASSWORD>',
    autocommit = True
)

# Get a cursor
cursor = conn.cursor()
# Select a database
conn.select_db("py_sql")
# Organize SQL statement
"""
    How to understand the followed code bock well?
    1.sql=...:
    I want to insert a row of data into this existing table "py_sql.orders",
    but I won't write firstly the specific value.
    2.cursor.execute(sql, (...)) is equivalent to dynamic generation:
    INSERT INTO orders(...) 
    VALUES ('2026-05-02', 1001, 200.5, 'Beijing')
"""
sql = """
    INSERT INTO py_sql.orders(order_date, order_id, money, province)
    VALUES(%s, %s, %s, %s)
    """
for record in all_data:
        cursor.execute(sql,(
            record.date,
            record.order_id,
            record.money,
            record.province
        ))
# Close connection
conn.close()

