"""
Present the INSERT operation on MySQL databases.

Summary:
INSERT INTO is a bit special because it requires either manual commit or automatic commit. Detailed codes  see notes
Method1 and Method2. I personally prefer Method1 because it is easy to configurate during the connection.
"""
# Pymysql is a package and Connection is a class
from pymysql import Connection

# Build a connection with MySQL
conn =   Connection(
    host = 'localhost', # host name (IP). It's on my laptop
    port = 3306, # default is 3306
    user = 'root', # administrator account
    passwd = '<PASSWORD>',
    autocommit = True # Method2: We can also automatic commit here
)

print(conn.get_server_info()) # 8.0.45: The version of MySQL

# Get a cursor
cursor = conn.cursor()
# Select a database
conn.select_db("testdb") # similar like "USE testdb"
# Use cursor and execute SQL
cursor.execute("INSERT INTO student values(10022, 'Jolin', 31, '女')")
# Confirm commit
"""
Method1: We can manual commit here
"""
# conn.commit()
# Close connection
conn.close()