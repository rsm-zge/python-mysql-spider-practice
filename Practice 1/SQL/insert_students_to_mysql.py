from faker import Faker
import random
import pymysql

fake = Faker("zh_CN")

majors = [
    "Business Analytics",
    "Computer Science",
    "Data Science",
    "Economics",
    "Finance",
    "Marketing",
    "Accounting",
    "Information Systems"
]

genders = ["Male", "Female"]

conn = pymysql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="miku3901",   # 改成你自己的 MySQL 密码
    database="internship_project",
    charset="utf8mb4"
)

cursor = conn.cursor()

insert_sql = """
INSERT INTO students
(student_no, name, gender, age, height_cm, major, email)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

num_students = 100

try:
    for i in range(1, num_students + 1):
        student_no = f"S{i:04d}"
        name = fake.name()
        gender = random.choice(genders)
        age = random.randint(18, 26)
        height_cm = round(random.uniform(155, 190), 1)
        major = random.choice(majors)
        email = fake.email()

        cursor.execute(insert_sql, (
            student_no,
            name,
            gender,
            age,
            height_cm,
            major,
            email
        ))

    conn.commit()
    print(f"成功插入 {num_students} 条学生数据")

except Exception as e:
    conn.rollback()
    print("插入失败，已回滚：", e)

finally:
    cursor.close()
    conn.close()