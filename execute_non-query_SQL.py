"""
Present basic operations on MySQL databases.
1.Execute non-query SQL
2.Execute SQL query

Summary:
1.Master how to connect to MySQL from the local
2.Understand different functionality between cursor and conn
conn is for connection
cursor is for execution SQL
"""
# Pymysql is a package and Connection is a class
from pymysql import Connection

# Build a connection with MySQL
conn =   Connection(
    host = 'localhost', # host name (IP). It's on my laptop
    port = 3306, # default is 3306
    user = 'root', # administrator account
    passwd = '<PASSWORD>', # the password of MySQL
)

print(conn.get_server_info()) # 8.0.45: The version of MySQL

# Get a cursor
cursor = conn.cursor()
# Select a database
conn.select_db("testdb") # similar like "USE testdb"
# Use cursor and execute SQL
cursor.execute("CREATE TABLE testdb_pymysql(id INT);") # It is optional to write ";" or not

# Close connection
conn.close()