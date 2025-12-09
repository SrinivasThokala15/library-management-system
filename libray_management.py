import sqlite3

# ---------- DATABASE & TABLE ----------

def get_connection():
    return sqlite3.connect("library.db")

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    # 🔴 This will remove old 'books' table (with old columns like total_copies)
    cursor.execute("DROP TABLE IF EXISTS books")

    # 🆕 Fresh table with only id, title, author, year
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER
    )
    """)
    conn.commit()
    conn.close()
    print("Table 'books' ready!")


# ---------- C - CREATE (INSERT) ----------

def add_book(title, author, year):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO books (title, author, year)
    VALUES (?, ?, ?)
    """, (title, author, year))
    conn.commit()
    conn.close()
    print(f"Book '{title}' added!")


# ---------- R - READ (SELECT) ----------

def view_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    conn.close()

    print("\n--- BOOK LIST ---")
    if not rows:
        print("No books found.")
    else:
        for row in rows:
            print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Year: {row[3]}")
    print("-----------------\n")


# ---------- U - UPDATE ----------

def update_book(book_id, new_title, new_author, new_year):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE books
    SET title = ?, author = ?, year = ?
    WHERE id = ?
    """, (new_title, new_author, new_year, book_id))
    conn.commit()
    conn.close()
    print(f"Book with ID {book_id} updated!")


# ---------- D - DELETE ----------

def delete_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
    print(f"Book with ID {book_id} deleted!")


# ---------- EXAMPLE USAGE ----------

if __name__ == "__main__":
    create_table()   # recreate table fresh each run

    # CREATE
    add_book("Python Basics", "Ashok", 2024)
    add_book("Data Structures", "Chinu", 2023)

    # READ
    view_books()

    # UPDATE (change book with id 1)
    update_book(1, "Python Advanced", "Ashok", 2025)

    # READ again
    view_books()

    # DELETE (delete book with id 2)
    delete_book(2)

    # READ again
    view_books()