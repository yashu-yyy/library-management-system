from database import (
    connect_database,
    create_database_if_not_exists,
    create_table_if_not_exists
)

from login import entry_point


def main():
    db_host = "localhost"

    user = input("ENTER DATABASE USER NAME: ")
    password = input("ENTER DATABASE PASSWORD: ")

    try:
        conn = connect_database(db_host, user, password)

        if conn.is_connected():
            print("CONNECTION ESTABLISHED SUCCESSFULLY")
        else:
            print("UNABLE TO CONNECT TO DATABASE")
            return

        create_database_if_not_exists()
        create_table_if_not_exists()

        entry_point()

    except Exception as e:
        print("UNABLE TO CONNECT WITH DATABASE")
        print("ERROR:", e)


if __name__ == "__main__":
    main()
