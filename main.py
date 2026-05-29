import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vijay010",
    database="db_test3",
)
cursor = conn.cursor()
#cursor.execute("""CREATE TABLE tb_slot3(id INT,name VARCHAR(20),age INT)""")
# cursor.execute("""INSERT INTO tb_slot3 VALUES(1,'ANU',20)""")
# cursor.execute("""INSERT INTO tb_slot3 VALUES(2,'vijay',21)""")
# cursor.execute("""INSERT INTO tb_slot3 VALUES(3,'abhi',22)""")
# cursor.execute(""" delete from tb_slot3 where id=1 """)
# cursor.execute("""UPDATE tb_slot3 SET age=21 where id=3""")
cursor.execute("""SELECT * FROM tb_slot3""")
for row in cursor.fetchall():
    print(row)
# conn.commit()
conn.close()
