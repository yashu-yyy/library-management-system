from database import fetch
import matplotlib.pyplot as plt


def library_summary():

    # Total number of book titles
    total_titles = fetch("""
    SELECT COUNT(*)
    FROM available_books
    """)[0][0]

    # Total copies available
    available_books = fetch("""
    SELECT SUM(quantity)
    FROM available_books
    """)[0][0]

    if available_books is None:
        available_books = 0

    # Total registered members
    total_members = fetch("""
    SELECT COUNT(*)
    FROM members
    """)[0][0]

    # Total issued books
    issued_books = fetch("""
    SELECT COUNT(*)
    FROM issued_books
    """)[0][0]

    print("\n" + "-" * 55)
    print("               LIBRARY SUMMARY")
    print("-" * 55)

    print(f"Total Book Titles      : {total_titles}")
    print(f"Available Book Copies  : {available_books}")
    print(f"Books Currently Issued : {issued_books}")
    print(f"Registered Members     : {total_members}")

    print("-" * 55)


def subject_wise_books():

    data = fetch("""
    SELECT subject, SUM(quantity)
    FROM available_books
    GROUP BY subject
    """)

    subjects = []
    quantities = []

    for subject, quantity in data:
        subjects.append(subject)
        quantities.append(quantity)

    plt.figure("Subject-wise Books")
    plt.bar(subjects, quantities)

    plt.title("Books Available by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Number of Books")

    plt.show()


def available_vs_issued():

    available = fetch("""
    SELECT SUM(quantity)
    FROM available_books
    """)[0][0]

    if available is None:
        available = 0

    issued = fetch("""
    SELECT COUNT(*)
    FROM issued_books
    """)[0][0]

    plt.figure("Library Status")

    plt.pie(
        [available, issued],
        labels=["Available", "Issued"],
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Available vs Issued Books")

    plt.show()


def report_menu():

    while True:

        print("""
---------------- REPORT ----------------

1. Library Summary
2. Subject-wise Books
3. Available vs Issued Books
4. Back

----------------------------------------
""")

        choice = input("ENTER YOUR CHOICE: ")

        if choice == "1":
            library_summary()

        elif choice == "2":
            subject_wise_books()

        elif choice == "3":
            available_vs_issued()

        elif choice == "4":
            break

        else:
            print("INVALID CHOICE.")