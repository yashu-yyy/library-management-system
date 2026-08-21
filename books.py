from database import fetch, execute


def add_books():
    while True:
        book_id = int(input("ENTER BOOK ID: "))

        data = fetch(
            "SELECT * FROM available_books WHERE id=%s",
            (book_id,)
        )

        if data:
            print("BOOK ID ALREADY EXISTS.\n")
            continue

        name = input("ENTER BOOK NAME: ")
        subject = input("ENTER SUBJECT: ")

        while True:
            quantity = int(input("ENTER NUMBER OF BOOKS: "))
            if quantity > 0:
                break
            print("QUANTITY MUST BE GREATER THAN 0.")

        execute(
            "INSERT INTO available_books VALUES (%s, %s, %s, %s)",
            (book_id, name, subject, quantity)
        )

        print("BOOK ADDED SUCCESSFULLY")

        choice = input("WANT TO ENTER MORE BOOKS? (Y/N): ")
        if choice not in ("Y", "y"):
            break


def remove_books():
    data = fetch("SELECT * FROM available_books")
    if not data:
        print("\nTHERE ARE NO BOOKS TO REMOVE.")
        return

    book_id = int(input("ENTER BOOK ID: "))
    data = fetch("SELECT * FROM available_books WHERE id=%s", (book_id,))

    if not data:
        print("INVALID BOOK ID.")
        return

    execute("DELETE FROM available_books WHERE id=%s", (book_id,))
    print("BOOK REMOVED SUCCESSFULLY.")

def display_available_books():
    data = fetch("SELECT * FROM available_books")

    if not data:
        print("NO BOOKS AVAILABLE")
        return

    print("-" * 60)
    print("BOOK ID | BOOK NAME | SUBJECT | QUANTITY")
    print("-" * 60)

    for book in data:
        print(*book, sep=" | ")