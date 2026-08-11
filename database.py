import sqlite3


class Database:

    def __init__(self):

        self.conn = sqlite3.connect("employee.db")
        self.cursor = self.conn.cursor()

        self.create_tables()

    # ---------------- CREATE TABLES ---------------- #

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            mobile TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            department TEXT,
            designation TEXT,
            salary REAL,
            address TEXT
        )
        """)

        self.cursor.execute("SELECT * FROM admin")

        if self.cursor.fetchone() is None:

            self.cursor.execute("""
            INSERT INTO admin(username,password)
            VALUES(?,?)
            """, ("admin", "1234"))

        self.conn.commit()

    # ---------------- LOGIN ---------------- #

    def check_login(self, username, password):

        self.cursor.execute("""
        SELECT * FROM admin
        WHERE username=? AND password=?
        """, (username, password))

        return self.cursor.fetchone()

    # ---------------- ADD EMPLOYEE ---------------- #

    def add_employee(
            self,
            name,
            mobile,
            email,
            department,
            designation,
            salary,
            address
    ):

        self.cursor.execute("""
        INSERT INTO employees
        (name,mobile,email,department,designation,salary,address)

        VALUES(?,?,?,?,?,?,?)
        """,

        (
            name,
            mobile,
            email,
            department,
            designation,
            salary,
            address
        ))

        self.conn.commit()

    # ---------------- VIEW ---------------- #

    def get_all_employees(self):

        self.cursor.execute("""
        SELECT * FROM employees
        """)

        return self.cursor.fetchall()

    # ---------------- SEARCH ---------------- #

    def search_employee(self, keyword):

        self.cursor.execute("""
        SELECT * FROM employees
        WHERE
        name LIKE ?
        OR mobile LIKE ?
        OR email LIKE ?
        """,

        (
            "%" + keyword + "%",
            "%" + keyword + "%",
            "%" + keyword + "%"
        ))

        return self.cursor.fetchall()

    # ---------------- UPDATE ---------------- #

    def update_employee(
            self,
            emp_id,
            name,
            mobile,
            email,
            department,
            designation,
            salary,
            address
    ):

        self.cursor.execute("""

        UPDATE employees

        SET

        name=?,
        mobile=?,
        email=?,
        department=?,
        designation=?,
        salary=?,
        address=?

        WHERE id=?

        """,

        (
            name,
            mobile,
            email,
            department,
            designation,
            salary,
            address,
            emp_id
        ))

        self.conn.commit()

    # ---------------- DELETE ---------------- #

    def delete_employee(self, emp_id):

        self.cursor.execute("""
        DELETE FROM employees
        WHERE id=?
        """, (emp_id,))

        self.conn.commit()

    # ---------------- DASHBOARD ---------------- #

    def total_employees(self):

        self.cursor.execute("""
        SELECT COUNT(*)
        FROM employees
        """)

        return self.cursor.fetchone()[0]

    def total_salary(self):

        self.cursor.execute("""
        SELECT SUM(salary)
        FROM employees
        """)

        data = self.cursor.fetchone()[0]

        return data if data else 0

    # ---------------- CLOSE ---------------- #

    def close(self):

        self.conn.close()


db = Database()