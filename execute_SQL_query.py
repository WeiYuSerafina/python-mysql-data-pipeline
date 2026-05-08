"""
Present basic operations on MySQL databases.
1.Execute non-query SQL
2.Execute SQL query

Summary:
1.Distinguish conn and cursor
conn manages: connection-level configuration which database to connect to, who the user, encoding method, etc.
cursor manages: SQL execution-level configuration, such as executing statements, retrieving results etc.
conn 管的是：连接级别的配置
负责连接数据库
管理整个会话（session）
可以：
选择数据库（select_db）
提交事务（commit）
回滚（rollback）
关闭连接（close
cursor 管的是：SQL执行层面的事情
执行语句
获取结果
2.Understand codes logic
3.Familiar with all functions
Connection(), cursor(), select_db(), execute(), fetchall(), close()
"""
from pymysql import Connection

# Build a connection with MySQL
conn = Connection(
    host = 'localhost', # Where wants to connect the database. Analogy: The address of the building your are looking for
    port = 3306, # Through which entry point should it be accessed. Analogy: The "specific room number" within that building
    user = 'root', # Tell the database "who you are"
    password = '<PASSWORD>' # "Prove who you are "
)

# Get a cursor
cursor = conn.cursor()
# Select a database
conn.select_db("testdb") # Why use conn instead of cursor? Answer see "1.Distinguish conn and cursor"
# Use the cursor to execute SQL statement
cursor.execute("SELECT * FROM student;")
# Get query results
"""
fetchall(): get all the query results
tuple example: ((1, 'Tom', 18), (2, 'Amy', 20)). In this case, tuple is nested many tuples.
"results: tuple": Retrieve all query results from the database and store them in a tuple variable named `results`.
从数据库中获取所有查询结果，并把它存到一个“元组类型”的变量 results 里
cursor.fetchall(): returns a tuple of rows, and each row is a tuple. ((1, 'Tom', 18), (2, 'Amy', 20))
"""
results: tuple = cursor.fetchall()
# results = cursor.fetchall()
for r in results:
    print(r)
# Close connection
cursor.close()


