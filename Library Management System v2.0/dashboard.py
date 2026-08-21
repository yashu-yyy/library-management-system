from books import (
    add_books,
    remove_books,
    display_available_books
)

from issue import (
    issue_books,
    return_books,
    display_issued_books
)

from report import report_menu

def main_menu(current_member):

    print("""
---------------------------------------------------------------------------------------------
                               LIBRARY MANAGEMENT SYSTEM
---------------------------------------------------------------------------------------------
""")

    while True:

        print(f"\nLOGGED IN AS: {current_member['name']} ({current_member['id']})")

        print("""
                    1. ADD BOOKS
                    2. REMOVE BOOKS
                    3. ISSUE BOOKS
                    4. RETURN BOOKS
                    5. AVAILABLE BOOKS
                    6. ISSUED BOOKS
                    7. REPORT
                    8. LOGOUT
""")

        choice = input("ENTER YOUR CHOICE: ")

        if choice == "1":
            add_books()

        elif choice == "2":
            remove_books()

        elif choice == "3":
            issue_books(current_member)

        elif choice == "4":
            return_books(current_member)

        elif choice == "5":
            display_available_books()

        elif choice == "6":
            display_issued_books()

        elif choice == "7":
            report_menu()

        elif choice == "8":
            print("LOGGED OUT SUCCESSFULLY.")
            break

        else:
            print("INVALID CHOICE.")