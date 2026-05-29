import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vijay010",
    database="db_test3",
)
cursor=conn.cursor()
# cursor.execute("""CREATE TABLE books(id INT PRIMARY KEY,name VARCHAR(50),quantity INT)""")
# cursor.execute("""INSERT INTO books VALUES(1,'Python',10),(2,'Java',5)""")
# cursor.execute("""CREATE TABLE students(sid INT PRIMARY KEY,sname VARCHAR(50),course VARCHAR(50))""")
# cursor.execute("""INSERT INTO students VALUES(101,'ANU','DSML'),(102,'RAHUL','PYTHON')""")
cursor.execute(("""SELECT * FROM books"""))
for row in cursor.fetchall():
    print(row)
conn.commit()
conn.close()
