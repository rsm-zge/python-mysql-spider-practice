import pymysql
from pymysql.cursors import DictCursor


class MySqlHelper:
    """
    A reusable helper class for MySQL operations.

    Features:
    - connect to MySQL
    - fetch one row
    - fetch all rows
    - execute INSERT / UPDATE / DELETE
    - execute batch operations
    - insert one dictionary record
    - insert multiple dictionary records
    - commit automatically
    - rollback when errors happen
    - close database connection
    """

    def __init__(
        self,
        host="localhost",
        port=3306,
        user="root",
        password=None,
        database="internship_project",
        charset="utf8mb4"
    ):
        if password is None:
            raise ValueError("MySQL password is required. Please pass password when creating MySqlHelper.")

        self.conn = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password="miku3901",
            database=database,
            charset=charset,
            cursorclass=DictCursor
        )

        self.cursor = self.conn.cursor()

    def fetch_one(self, sql, params=None):
        """
        Execute a SELECT query and return one row as a dictionary.
        """
        self.cursor.execute(sql, params)
        return self.cursor.fetchone()

    def fetch_all(self, sql, params=None):
        """
        Execute a SELECT query and return all rows as a list of dictionaries.
        """
        self.cursor.execute(sql, params)
        return self.cursor.fetchall()

    def execute(self, sql, params=None):
        """
        Execute INSERT, UPDATE, DELETE, CREATE, ALTER, DROP, etc.

        Returns:
            affected_rows: number of affected rows.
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

    def insert_one(self, table_name, data):
        """
        Insert one row into a table using a dictionary.

        Example:
            data = {
                "student_no": "S0001",
                "name": "Alice",
                "gender": "Female"
            }

            db.insert_one("students", data)
        """
        if not data:
            return 0

        columns = ", ".join(data.keys())
        placeholders = ", ".join(["%s"] * len(data))
        values = tuple(data.values())

        sql = f"""
        INSERT INTO {table_name} ({columns})
        VALUES ({placeholders});
        """

        return self.execute(sql, values)

    def insert_many(self, table_name, data_list):
        """
        Insert multiple rows into a table using a list of dictionaries.

        Example:
            data_list = [
                {"rank_no": 1, "keyword": "topic A", "source": "baidu"},
                {"rank_no": 2, "keyword": "topic B", "source": "baidu"}
            ]

            db.insert_many("baidu_hot_search", data_list)
        """
        if not data_list:
            return 0

        columns = ", ".join(data_list[0].keys())
        placeholders = ", ".join(["%s"] * len(data_list[0]))
        values = [tuple(item.values()) for item in data_list]

        sql = f"""
        INSERT INTO {table_name} ({columns})
        VALUES ({placeholders});
        """

        return self.execute_many(sql, values)

    def close(self):
        """
        Close cursor and database connection.
        """
        self.cursor.close()
        self.conn.close()