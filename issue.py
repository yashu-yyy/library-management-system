from database import fetch, execute


def issue_books(current_member):
    member_name = current_member["name"]
    member_id = current_member["id"]

    while True:
        book_id = int(input("ENTER BOOK ID: "))
        data = fetch("SELECT * FROM available_books WHERE id=%s", (book_id,))

        if not data:
            print("BOOK NOT FOUND.")
        else:
            db_book_id, book_name, subject, quantity = data[0]

            print("\nBOOK FOUND")
            print("BOOK NAME :", book_name)
            print("SUBJECT   :", subject)
            print("AVAILABLE :", quantity)

            if quantity > 0:
                execute(
                    "INSERT INTO issued_books (id, name, subject, m_name, m_id) VALUES(%s, %s, %s, %s, %s)",
                    (db_book_id, book_name, subject, member_name, member_id)
                )
                execute(
                    "UPDATE available_books SET quantity = quantity - 1 WHERE id = %s",
                    (db_book_id,)
                )
                print("\nBOOK ISSUED SUCCESSFULLY!")
            else:
                print("BOOK IS CURRENTLY OUT OF STOCK.")

        choice = input("\nISSUE ANOTHER BOOK? (Y/N): ")
        if choice.lower() != "y":
            break


def return_books(current_member):
    member_id = current_member["id"]

    data = fetch("SELECT * FROM issued_books WHERE m_id=%s", (member_id,))
    if not data:
        print("YOU HAVE NOT ISSUED ANY BOOKS.")
        return

    while True:
        book_id = int(input("ENTER BOOK ID: "))
        data = fetch(
            "SELECT * FROM issued_books WHERE id=%s AND m_id=%s",
            (book_id, member_id)
        )

        if not data:
            print("THIS BOOK WAS NOT ISSUED TO YOU.")
        else:
            execute(
                "DELETE FROM issued_books WHERE id=%s AND m_id=%s LIMIT 1",
                (book_id, member_id)
            )
            execute(
                "UPDATE available_books SET quantity = quantity + 1 WHERE id=%s",
                (book_id,)
            )
            print("BOOK RETURNED SUCCESSFULLY!")

        choice = input("\nRETURN ANOTHER BOOK? (Y/N): ")
        if choice.lower() != "y":
            break

def display_issued_books():

    data = fetch("SELECT * FROM issued_books")

    if not data:
        print("\nNO BOOKS HAVE BEEN ISSUED.")
        return

    print("\nISSUE_ID | BOOK_ID | BOOK_NAME | SUBJECT | MEMBER_NAME | MEMBER_ID")

    for row in data:

        issue_id, book_id, book_name, subject, member_name, member_id = row

        print(
            issue_id,
            book_id,
            book_name,
            subject,
            member_name,
            member_id,
            sep=" | "
        )