import mysql.connector

conn = None


def connect_database(host, user, password):
    global conn

    conn = mysql.connector.connect(
        host=host,
        user=user,
        password=password
    )

    return conn


def create_database_if_not_exists():
    cur = conn.cursor()

    cur.execute("CREATE DATABASE IF NOT EXISTS library_manage")
    cur.execute("USE library_manage")

    cur.close()


def create_table_if_not_exists():
    cur = conn.cursor()

    # Members Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS members(
            m_id VARCHAR(4) PRIMARY KEY,
            username VARCHAR(20) UNIQUE NOT NULL,
            password VARCHAR(30) NOT NULL,
            m_name VARCHAR(40) NOT NULL,
            phone_no VARCHAR(14),
            email_id VARCHAR(40)
        )
    """)

    # Available Books Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS available_books(
            id INT PRIMARY KEY,
            name VARCHAR(40) NOT NULL,
            subject VARCHAR(30) NOT NULL,
            quantity INT NOT NULL
        )
    """)

    # Issued Books Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS issued_books(
            issue_id INT AUTO_INCREMENT PRIMARY KEY,
            id INT NOT NULL,
            name VARCHAR(40) NOT NULL,
            subject VARCHAR(30) NOT NULL,
            m_name VARCHAR(40) NOT NULL,
            m_id VARCHAR(4) NOT NULL,

            FOREIGN KEY(id)
                REFERENCES available_books(id)
                ON UPDATE CASCADE
                ON DELETE RESTRICT,

            FOREIGN KEY(m_id)
                REFERENCES members(m_id)
                ON UPDATE CASCADE
                ON DELETE RESTRICT
        )
    """)

    conn.commit()
    cur.close()


def execute(query, params=None):
    cur = conn.cursor()
    cur.execute(query, params or ())
    conn.commit()
    cur.close()


def fetch(query, params=None):
    cur = conn.cursor()
    cur.execute(query, params or ())
    data = cur.fetchall()
    cur.close()
    return data