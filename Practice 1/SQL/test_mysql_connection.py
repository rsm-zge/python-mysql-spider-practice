import pymysql

conn = pymysql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="miku3901",
    database="internship_project",
    charset="utf8mb4"
)

cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM students;")

result = cursor.fetchone()

print("students 表中的记录数量：", result[0])

cursor.close()
conn.close()