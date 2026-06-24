import pymysql


class MySqlHelper:
    """
    A simple helper class for MySQL operations.

    This class is designed to simplify common MySQL tasks such as:
    - connecting to a database
    - executing SELECT queries
    - executing INSERT, UPDATE, DELETE statements
    - committing changes
    - rolling back when errors happen
    """

    def __init__(
        self,
        host="localhost",
        port=3306,
        user="root",
        password="miku3901",
        database="internship_project",
        charset="utf8mb4"
    ):
        """
        Initialize the database connection.

        Parameters:
            host: MySQL server address
            port: MySQL port number
            user: MySQL username
            password: MySQL password
            database: database name
            charset: character set
        """
        self.conn = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            charset=charset
        )

        self.cursor = self.conn.cursor()

    def fetch_one(self, sql, params=None):
        """
        Execute a SELECT query and return one row.

        Example:
            db.fetch_one("SELECT COUNT(*) FROM students;")
            db.fetch_one(
                "SELECT * FROM students WHERE student_no = %s;",
                ("S0001",)
            )
        """
        self.cursor.execute(sql, params)
        return self.cursor.fetchone()

    def fetch_all(self, sql, params=None):
        """
        Execute a SELECT query and return all rows.

        Example:
            db.fetch_all("SELECT * FROM students LIMIT %s;", (10,))
        """
        self.cursor.execute(sql, params)
        return self.cursor.fetchall()

    def execute(self, sql, params=None):
        """
        Execute INSERT, UPDATE, or DELETE statement.

        Returns:
            affected_rows: number of rows affected by this operation.
        """
        try:
            affected_rows = self.cursor.execute(sql, params)
            self.conn.commit()
            return affected_rows

        except Exception as e:
            self.conn.rollback()
            print("SQL execution failed. Transaction rolled back.")
            print("Error:", e)
            raise

    def execute_many(self, sql, data_list):
        """
        Execute batch INSERT, UPDATE, or DELETE.

        Example:
            sql = '''
            INSERT INTO students
            (student_no, name, gender, age, height_cm, major, email)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            '''

            data_list = [
                ("S0001", "Alice", "Female", 20, 165.5, "Data Science", "a@test.com"),
                ("S0002", "Bob", "Male", 21, 178.0, "Finance", "b@test.com")
            ]

            db.execute_many(sql, data_list)
        """
        try:
            affected_rows = self.cursor.executemany(sql, data_list)
            self.conn.commit()
            return affected_rows

        except Exception as e:
            self.conn.rollback()
            print("Batch SQL execution failed. Transaction rolled back.")
            print("Error:", e)
            raise

    def close(self):
        """
        Close cursor and database connection.
        """
        self.cursor.close()
        self.conn.close()