from mysql_helper import MySqlHelper


db = MySqlHelper(password="miku3901")

# 1. 查询学生总数
count_result = db.fetch_one("SELECT COUNT(*) FROM students;")
print("学生总数：", count_result[0])


# 2. 查询前 5 个学生
students = db.fetch_all(
    """
    SELECT student_no, name, gender, age, height_cm, major
    FROM students
    ORDER BY student_no
    LIMIT %s;
    """,
    (5,)
)

print("\n前 5 个学生：")
for student in students:
    print(student)


# 3. 查询某一个学生
student = db.fetch_one(
    """
    SELECT student_no, name, height_cm, major
    FROM students
    WHERE student_no = %s;
    """,
    ("S0001",)
)

print("\nS0001 学生信息：")
print(student)


# 4. 修改一个学生的身高
affected_rows = db.execute(
    """
    UPDATE students
    SET height_cm = %s
    WHERE student_no = %s;
    """,
    (180.0, "S0001")
)

print("\n修改影响行数：", affected_rows)


# 5. 查询修改后的结果
updated_student = db.fetch_one(
    """
    SELECT student_no, name, height_cm
    FROM students
    WHERE student_no = %s;
    """,
    ("S0001",)
)

print("\n修改后的 S0001：")
print(updated_student)


# 6. 插入一条测试学生
# 注意：如果 S9999 已经存在，再运行会报 Duplicate entry
affected_rows = db.execute(
    """
    INSERT INTO students
    (student_no, name, gender, age, height_cm, major, email)
    VALUES (%s, %s, %s, %s, %s, %s, %s);
    """,
    (
        "S9999",
        "测试学生",
        "Male",
        22,
        175.0,
        "Business Analytics",
        "test_student@example.com"
    )
)

print("\n插入影响行数：", affected_rows)


# 7. 删除刚刚插入的测试学生
affected_rows = db.execute(
    """
    DELETE FROM students
    WHERE student_no = %s;
    """,
    ("S9999",)
)

print("\n删除影响行数：", affected_rows)


db.close()