from mysql_helper import MySqlHelper


class MySqlHelperTester:
    """
    Tester class for MySqlHelper.

    This class tests:
    - fetch_one()
    - fetch_all()
    - execute()
    - insert_one()
    - insert_many()
    """

    def __init__(self):
        self.db = MySqlHelper(
            host="localhost",
            port=3306,
            user="root",
            password="miku3901",
            database="internship_project"
        )

    def test_fetch_one(self):
        result = self.db.fetch_one("SELECT COUNT(*) AS total_students FROM students;")

        print("\n1. Test fetch_one()")
        print("Student count:")
        print(result)

    def test_fetch_all(self):
        students = self.db.fetch_all(
            """
            SELECT student_no, name, gender, age, height_cm, major
            FROM students
            ORDER BY student_no
            LIMIT %s;
            """,
            (5,)
        )

        print("\n2. Test fetch_all()")
        print("First 5 students:")
        for student in students:
            print(student)

    def test_execute_update(self):
        affected_rows = self.db.execute(
            """
            UPDATE students
            SET height_cm = %s
            WHERE student_no = %s;
            """,
            (180.0, "S0001")
        )

        updated_student = self.db.fetch_one(
            """
            SELECT student_no, name, height_cm
            FROM students
            WHERE student_no = %s;
            """,
            ("S0001",)
        )

        print("\n3. Test execute() - UPDATE")
        print("Affected rows:", affected_rows)
        print("Updated student:")
        print(updated_student)

    def test_insert_one(self):
        test_student = {
            "student_no": "S9998",
            "name": "测试学生A",
            "gender": "Male",
            "age": 22,
            "height_cm": 175.0,
            "major": "Business Analytics",
            "email": "test_student_a@example.com"
        }

        affected_rows = self.db.insert_one("students", test_student)

        inserted_student = self.db.fetch_one(
            """
            SELECT student_no, name, gender, age, height_cm, major, email
            FROM students
            WHERE student_no = %s;
            """,
            ("S9998",)
        )

        print("\n4. Test insert_one()")
        print("Affected rows:", affected_rows)
        print("Inserted student:")
        print(inserted_student)

    def test_insert_many(self):
        test_students = [
            {
                "student_no": "S9999",
                "name": "测试学生B",
                "gender": "Female",
                "age": 21,
                "height_cm": 165.5,
                "major": "Data Science",
                "email": "test_student_b@example.com"
            },
            {
                "student_no": "S10000",
                "name": "测试学生C",
                "gender": "Male",
                "age": 23,
                "height_cm": 178.2,
                "major": "Finance",
                "email": "test_student_c@example.com"
            }
        ]

        affected_rows = self.db.insert_many("students", test_students)

        inserted_students = self.db.fetch_all(
            """
            SELECT student_no, name, gender, age, height_cm, major, email
            FROM students
            WHERE student_no IN (%s, %s);
            """,
            ("S9999", "S10000")
        )

        print("\n5. Test insert_many()")
        print("Affected rows:", affected_rows)
        print("Inserted students:")
        for student in inserted_students:
            print(student)

    def clean_test_data(self):
        affected_rows = self.db.execute(
            """
            DELETE FROM students
            WHERE student_no IN (%s, %s, %s);
            """,
            ("S9998", "S9999", "S10000")
        )

        print("\n6. Clean test data")
        print("Deleted rows:", affected_rows)

    def run(self):
        try:
            self.test_fetch_one()
            self.test_fetch_all()
            self.test_execute_update()
            self.test_insert_one()
            self.test_insert_many()
            self.clean_test_data()

        finally:
            self.db.close()


if __name__ == "__main__":
    tester = MySqlHelperTester()
    tester.run()