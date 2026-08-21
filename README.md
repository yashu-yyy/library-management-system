# Library Management System

## Overview
A command-line Library Management System built in Python with a MySQL database backend. Members can register, log in, and manage book inventory — adding/removing books, issuing/returning them to members, and viewing visual reports on library activity.

Originally built as a single-file school project (~300 lines). Refactored into modular components as a learning exercise in structuring larger Python applications — separated login and registration into their own flow, replaced random member ID assignment with sequential, dedicated ID generation, reduced repeated user-detail prompts across steps, and added a new reports dashboard that wasn't part of the original assignment.

## Tech Stack
Python, MySQL (via `mysql.connector`), Matplotlib (for report charts)

## Features
- **Member registration & login** — secure username/password-based access, with auto-generated member IDs (e.g. `M001`, `M002`, ...).
- **Book management** — add new books with ID, name, subject, and quantity; remove books from inventory.
- **Issue/return system** — issue books to logged-in members (checks stock availability), and return them with automatic quantity updates.
- **Live inventory view** — display all available books and all currently issued books.
- **Reports dashboard** (added during refactor):
  - Library summary (total titles, available copies, books issued, registered members)
  - Subject-wise book distribution (bar chart)
  - Available vs. issued books (pie chart)

## Project Structure
The system is split into focused modules rather than one large script:

| File | Responsibility |
|---|---|
| `main.py` | Entry point — connects to the database, sets up tables, launches the app |
| `database.py` | Handles all MySQL connection, query execution, and fetch operations |
| `login.py` | Login and registration flow, main entry menu |
| `members.py` | Member registration and ID generation |
| `dashboard.py` | Main menu after login, routes to all other modules |
| `books.py` | Add, remove, and display available books |
| `issue.py` | Issue and return books, display issued books |
| `report.py` | Library summary stats and visual reports (Matplotlib) |

## How It Works
1. Run `main.py`, enter your MySQL credentials.
2. The database and required tables (`members`, `available_books`, `issued_books`) are created automatically if they don't exist.
3. Log in or register as a member.
4. From the main menu, manage books, issue/return them, or view reports.

## Setup
```bash
pip install mysql-connector-python matplotlib
python main.py
```
Requires a running local MySQL server.

## Future Improvements
- Password hashing (currently stored in plain text)
- Input validation
- A GUI or web-based front end
