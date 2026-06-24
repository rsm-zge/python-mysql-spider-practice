from mysql_helper import MySqlHelper


db = MySqlHelper(password="miku3901")

count_result = db.fetch_one("SELECT COUNT(*) FROM students;")
print("学生总数：", count_result[0])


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

affected_rows = db.execute(
    """
    UPDATE students
    SET height_cm = %s
    WHERE student_no = %s;
    """,
    (180.0, "S0001")
)

print("\n修改影响行数：", affected_rows)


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


affected_rows = db.execute(
    """
    DELETE FROM students
    WHERE student_no = %s;
    """,
    ("S9999",)
)

print("\n删除影响行数：", affected_rows)


db.close()