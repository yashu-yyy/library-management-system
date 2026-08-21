from database import fetch
from members import register_member
from dashboard import main_menu


def login():
    print("\n----- LOGIN -----")

    username = input("ENTER USERNAME: ")
    password = input("ENTER PASSWORD: ")

    data = fetch(
        "SELECT m_id, username, m_name FROM members WHERE username=%s AND password=%s",
        (username, password)
    )

    if data:
        member_id, username, name = data[0]

        print("\nLOGIN SUCCESSFUL!")
        print("WELCOME,", name)

        return {
            "id": member_id,
            "username": username,
            "name": name
        }

    print("\nINVALID USERNAME OR PASSWORD.")
    return None


def register():
    print("\n----- CREATE ACCOUNT -----")

    while True:
        username = input("CHOOSE A USERNAME: ")

        data = fetch("SELECT * FROM members WHERE username=%s", (username,))

        if data:
            print("USERNAME ALREADY EXISTS. TRY ANOTHER ONE.\n")
        else:
            break

    while True:
        password = input("CREATE PASSWORD: ")
        confirm_password = input("CONFIRM PASSWORD: ")

        if password == confirm_password:
            break

        print("PASSWORDS DO NOT MATCH. TRY AGAIN.\n")

    member = register_member(username, password)

    print("\nACCOUNT CREATED SUCCESSFULLY!")

    return member


def entry_point():

    while True:

        print("""
------------------------------
        LIBRARY LOGIN
------------------------------
1. LOGIN
2. REGISTER
3. EXIT
""")

        choice = input("ENTER YOUR CHOICE: ")

        if choice == "1":
            current_member = login()
            if current_member:
                main_menu(current_member)

        elif choice == "2":
            current_member = register()
            main_menu(current_member)

        elif choice == "3":
            print("THANK YOU FOR USING THE LIBRARY MANAGEMENT SYSTEM.")
            break

        else:
            print("INVALID CHOICE.")