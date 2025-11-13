import mysql.connector
from mysql.connector import Error
from datetime import date

# ----------------------
# DATABASE CONNECTION
# ----------------------
def connect_to_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Qa#7291070798",
            database="library_database"
        )
        if conn.is_connected():
            print("Connected to MySQL database successfully!")
            return conn
    except Error as e:
        print("Database connection error:", e)
    return None


# ----------------------
# HELPER FUNCTIONS
# ----------------------
def next_book_id(conn):
    cur = conn.cursor()
    cur.execute("SELECT book_id FROM Books_data WHERE book_id LIKE 'B%'")
    rows = cur.fetchall()
    max_n = 0
    for (bid,) in rows:
        try:
            n = int(bid[1:])
            max_n = max(max_n, n)
        except:
            pass
    return f"B{max_n + 1}"


def book_exists(conn, book_id):
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM Books_data WHERE book_id = %s", (book_id,))
    return cur.fetchone() is not None


def member_exists(conn, member_id):
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM members WHERE member_id = %s", (member_id,))
    return cur.fetchone() is not None


def is_currently_issued(conn, book_id):
    cur = conn.cursor()
    cur.execute(
        "SELECT 1 FROM book_transactions WHERE book_id = %s AND status = 'Issued'",
        (book_id,)
    )
    return cur.fetchone() is not None


# ----------------------
# CORE FUNCTIONS
# ----------------------
def add_new_book(conn):
    print("\n--- Add New Book ---")
    title = input("Enter book title: ").strip()
    author = input("Enter book author: ").strip()

    if not title or not author:
        print("Title/Author cannot be empty!")
        return

    book_id = next_book_id(conn)
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO Books_data (book_id, title, author) VALUES (%s, %s, %s)",
            (book_id, title, author)
        )
        conn.commit()
        print(f"Book Added Successfully! Book ID = {book_id}")
    except Error as e:
        print("Error adding book:", e)


def display_all_books(conn):
    print("\n--- All Books ---")
    cur = conn.cursor()
    cur.execute("SELECT * FROM Books_data ORDER BY book_id")
    rows = cur.fetchall()

    if not rows:
        print("No books available.")
        return

    print(f"{'Book ID':<8} {'Title':<40} {'Author'}")
    print("-" * 70)
    for r in rows:
        print(f"{r[0]:<8} {r[1]:<40} {r[2]}")


def issue_book(conn):
    print("\n--- Issue Book ---")
    book_id = input("Enter Book ID (e.g., B1): ").strip()
    member_id = input("Enter Member ID (e.g., M1): ").strip()

    if not book_exists(conn, book_id):
        print("Invalid Book ID.")
        return

    if not member_exists(conn, member_id):
        print("Invalid Member ID.")
        return

    if is_currently_issued(conn, book_id):
        print("This book is currently issued and cannot be issued again.")
        return

    cur = conn.cursor()
    try:
        today = date.today()
        cur.execute(
            "INSERT INTO book_transactions (book_id, member_id, issue_date, return_date, status) VALUES (%s,%s,%s,%s,%s)",
            (book_id, member_id, today, None, "Issued")
        )
        conn.commit()
        print(f"Book {book_id} issued to {member_id} on {today}.")
    except Error as e:
        print("Error issuing book:", e)


def return_book(conn):
    print("\n--- Return Book ---")
    book_id = input("Enter Book ID (e.g., B1): ").strip()
    member_id = input("Enter Member ID (e.g., M1): ").strip()

    if not book_exists(conn, book_id):
        print("Invalid Book ID.")
        return

    if not member_exists(conn, member_id):
        print("Invalid Member ID.")
        return

    cur = conn.cursor()
    cur.execute(
        "SELECT issue_date FROM book_transactions WHERE book_id=%s AND member_id=%s AND status='Issued'",
        (book_id, member_id)
    )
    row = cur.fetchone()

    if not row:
        print("This book is not issued to this member.")
        return

    try:
        today = date.today()
        cur.execute(
            "UPDATE book_transactions SET return_date=%s, status='Returned' WHERE book_id=%s AND member_id=%s AND status='Issued'",
            (today, book_id, member_id)
        )
        conn.commit()
        print(f"Book {book_id} successfully returned by {member_id}.")
    except Error as e:
        print("Error returning book:", e)


def display_all_transactions(conn):
    print("\n--- All Transactions ---")
    cur = conn.cursor()
    cur.execute("""
    SELECT t.book_id, b.title, t.member_id, m.name, 
           t.issue_date, t.return_date, t.status
    FROM book_transactions t
    LEFT JOIN Books_data b ON t.book_id = b.book_id
    LEFT JOIN members m ON t.member_id = m.member_id
    ORDER BY t.issue_date DESC
    """)

    rows = cur.fetchall()

    if not rows:
        print("No transactions found.")
        return

    print(f"{'BookID':<8} {'Title':<30} {'MemberID':<10} {'Name':<20} {'Issued':<12} {'Returned':<12} {'Status'}")
    print("-" * 110)
    for r in rows:
        print(f"{r[0]:<8} {r[1][:28]:<30} {r[2]:<10} {r[3][:18]:<20} {str(r[4]):<12} {str(r[5]):<12} {r[6]}")


def search_book(conn):
    print("\n--- Search Book (by Title/Author) ---")
    keyword = input("Enter keyword: ").strip()
    like = f"%{keyword}%"

    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM Books_data WHERE title LIKE %s OR author LIKE %s",
        (like, like)
    )
    rows = cur.fetchall()

    if not rows:
        print("No matching books found.")
        return

    print(f"{'Book ID':<8} {'Title':<40} {'Author':<25} {'Available'}")
    print("-" * 85)
    for r in rows:
        available = "Yes" if not is_currently_issued(conn, r[0]) else "No (Issued)"
        print(f"{r[0]:<8} {r[1][:38]:<40} {r[2][:23]:<25} {available}")


def view_issued_books(conn):
    print("\n--- Currently Issued Books ---")
    cur = conn.cursor()
    cur.execute("""
    SELECT t.book_id, b.title, t.member_id, m.name, t.issue_date
    FROM book_transactions t
    LEFT JOIN Books_data b ON t.book_id = b.book_id
    LEFT JOIN members m ON t.member_id = m.member_id
    WHERE t.status = 'Issued'
    """)

    rows = cur.fetchall()
    if not rows:
        print("No books are currently issued.")
        return

    print(f"{'BookID':<8} {'Title':<30} {'MemberID':<10} {'Name':<20} {'Issued'}")
    for r in rows:
        print(f"{r[0]:<8} {r[1][:28]:<30} {r[2]:<10} {r[3][:18]:<20} {str(r[4])}")


def view_returned_books(conn):
    print("\n--- Returned Books ---")
    cur = conn.cursor()
    cur.execute("""
    SELECT t.book_id, b.title, t.member_id, m.name, t.issue_date, t.return_date
    FROM book_transactions t
    LEFT JOIN Books_data b ON t.book_id = b.book_id
    LEFT JOIN members m ON t.member_id = m.member_id
    WHERE t.status = 'Returned'
    """)

    rows = cur.fetchall()

    if not rows:
        print("No returned book records.")
        return

    print(f"{'BookID':<8} {'Title':<30} {'MemberID':<10} {'Name':<20} {'Issued':<12} {'Returned'}")
    for r in rows:
        print(f"{r[0]:<8} {r[1][:28]:<30} {r[2]:<10} {r[3][:18]:<20} {str(r[4]):<12} {str(r[5])}")


def member_borrowing_history(conn):
    print("\n--- Member Borrowing History ---")
    member_id = input("Enter Member ID: ").strip()

    if not member_exists(conn, member_id):
        print("Member not found.")
        return

    cur = conn.cursor()
    cur.execute("""
    SELECT t.book_id, b.title, t.issue_date, t.return_date, t.status
    FROM book_transactions t
    LEFT JOIN Books_data b ON t.book_id = b.book_id
    WHERE t.member_id = %s
    ORDER BY t.issue_date DESC
    """, (member_id,))

    rows = cur.fetchall()

    if not rows:
        print("No history found for this member.")
        return

    print(f"{'BookID':<8} {'Title':<30} {'Issued':<12} {'Returned':<12} {'Status'}")
    for r in rows:
        print(f"{r[0]:<8} {r[1][:28]:<30} {str(r[2]):<12} {str(r[3]):<12} {r[4]}")


def exit_program(conn):
    if conn:
        conn.close()
    print("Exiting program... Goodbye!")



# ----------------------
# MAIN MENU LOOP
# ----------------------
def main():
    conn = connect_to_db()
    if not conn:
        return

    while True:
        print("\n📚 LIBRARY MANAGEMENT SYSTEM")
        print("1. Add New Book")
        print("2. Display All Books")
        print("3. Issue a Book")
        print("4. Return a Book")
        print("5. Display All Transactions")
        print("6. Search Book")
        print("7. View All Issued Books")
        print("8. View All Returned Books")
        print("9. Member Borrowing History")
        print("10. Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == '1':
            add_new_book(conn)
        elif choice == '2':
            display_all_books(conn)
        elif choice == '3':
            issue_book(conn)
        elif choice == '4':
            return_book(conn)
        elif choice == '5':
            display_all_transactions(conn)
        elif choice == '6':
            search_book(conn)
        elif choice == '7':
            view_issued_books(conn)
        elif choice == '8':
            view_returned_books(conn)
        elif choice == '9':
            member_borrowing_history(conn)
        elif choice == '10':
            exit_program(conn)
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
