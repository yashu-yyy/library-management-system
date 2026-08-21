from database import fetch, execute


def generate_member_id():
    data = fetch("""
        SELECT m_id
        FROM members
        ORDER BY m_id DESC
        LIMIT 1
    """)

    if not data:
        return "M001"

    last_id = data[0][0]
    number = int(last_id[1:]) + 1

    return "M{:03d}".format(number)


def register_member(username, password):
    print("\n----- MEMBER REGISTRATION -----")

    member_id = generate_member_id()

    name = input("ENTER YOUR NAME: ")
    phone = input("ENTER YOUR PHONE NUMBER: ")
    email = input("ENTER YOUR EMAIL-ID: ")

    execute(
        "INSERT INTO members VALUES(%s, %s, %s, %s, %s, %s)",
        (member_id, username, password, name, phone, email)
    )

    print("\nREGISTRATION SUCCESSFUL!")
    print("YOUR MEMBER ID IS:", member_id)

    return {
        "id": member_id,
        "username": username,
        "name": name
    }