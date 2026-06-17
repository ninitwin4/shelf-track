import sqlite3
import unittest
from contextlib import closing


def setup_database():
    """Connect to the database and create the book and author tables
    if they don't exist."""
    with closing(sqlite3.connect('ebookstore.db')) as conn:
        cursor = conn.cursor()

        # Create the book table with authorID as a foreign key
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS book (
                id INTEGER PRIMARY KEY,
                title TEXT,
                authorID INTEGER,
                qty INTEGER,
                FOREIGN KEY (authorID) REFERENCES author(id)
            )
        """)

        # Create the author table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS author (
                id INTEGER PRIMARY KEY,
                name TEXT,
                country TEXT
            )
        """)

        # Starter data for the book table
        books = [
            (3001, 'A Tale of Two Cities', 1290, 30),
            (3002, "Harry Potter and the Philosopher's Stone", 8937, 40),
            (3003, 'The Lion, the Witch and the Wardrobe', 2356, 25),
            (3004, 'The Lord of the Rings', 6380, 37),
            (3005, "Alice's Adventures in Wonderland", 5620, 12)
        ]

        cursor.executemany(
            "INSERT OR IGNORE INTO book VALUES (?, ?, ?, ?)",
            books
        )

        # Starter data for the author table
        authors = [
            (1290, 'Charles Dickens', 'England'),
            (8937, 'J.K. Rowling', 'England'),
            (2356, 'C.S. Lewis', 'Ireland'),
            (6380, 'J.R.R. Tolkien', 'South Africa'),
            (5620, 'Lewis Carroll', 'England')
        ]

        cursor.executemany(
            "INSERT OR IGNORE INTO author VALUES (?, ?, ?)",
            authors
        )
        conn.commit()


def get_valid_id(prompt):
    """Prompt repeatedly until a valid 4-digit integer ID is entered
    then return it."""
    while True:
        user_input = input(prompt)
        if not user_input.isdigit():
            print("Invalid input. Please enter numbers only.")
            continue
        if len(user_input) != 4:
            print("ID must be exactly 4 digits.")
            continue
        return int(user_input)


def is_valid_id(user_input):
    """Return True if the input is exactly 4 digits, otherwise False."""
    if not user_input.isdigit():
        return False
    if len(user_input) != 4:
        return False
    return True


def get_valid_qty(prompt):
    """Prompt repeatedly until a valid whole number
    is entered then return it."""
    while True:
        user_input = input(prompt)
        if not user_input.isdigit():
            print("Invalid input. Please enter a whole number.")
            continue
        return int(user_input)


def enter_book():
    """Prompt for book details and insert a new book into the database."""
    book_id = get_valid_id("Enter the book ID: ")
    title = input("Enter book title: ")
    author_id = get_valid_id("Enter author ID: ")
    qty = get_valid_qty("Enter quantity: ")

    try:
        with closing(sqlite3.connect('ebookstore.db')) as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON;")
            cursor.execute(
                "INSERT INTO book VALUES (?, ?, ?, ?)",
                (book_id, title, author_id, qty)
            )
            conn.commit()
        print("Book added successfully.")
    except sqlite3.IntegrityError as error:
        if "FOREIGN KEY" in str(error):
            print(
                "That author ID does not exist. "
                "Please add the author first."
            )
        else:
            print(
                "A book with that ID already exists. "
                "Please use a different ID."
            )


def update_book():
    """Update a book's quantity, title, or author ID
    based on the clerk's choice."""
    book_id = get_valid_id("Enter the book ID: ")

    print("""
    What would you like to update?
    1. Quantity (default)
    2. Title
    3. Author ID
    """)

    column_choice = input("Enter your choice: ")

    with closing(sqlite3.connect('ebookstore.db')) as conn:
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        if column_choice == "2":
            new_title = input("Enter the new title: ")
            cursor.execute(
                "UPDATE book SET title = ? WHERE id = ?",
                (new_title, book_id)
            )
        elif column_choice == "3":
            author_id = get_valid_id("Enter author ID: ")
            cursor.execute(
                "UPDATE book SET authorID = ? WHERE id = ?",
                (author_id, book_id)
            )
        # Default to updating quantity if the choice isn't 2 or 3
        else:
            new_qty = get_valid_qty("Enter quantity: ")
            cursor.execute(
                "UPDATE book SET qty = ? WHERE id = ?",
                (new_qty, book_id)
            )
        conn.commit()
    print("Book updated successfully.")


def delete_book():
    """Prompt for a book ID and delete the matching book
    from the database."""
    book_id = get_valid_id("Enter the book ID: ")

    with closing(sqlite3.connect('ebookstore.db')) as conn:
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")
        cursor.execute(
            "DELETE FROM book WHERE id = ?",
            (book_id,)
        )
        conn.commit()
    print("Book deleted successfully.")


def search_books():
    """Prompt for a book ID and display the matching book
    if found."""
    book_id = get_valid_id("Enter the book ID: ")

    with closing(sqlite3.connect('ebookstore.db')) as conn:
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")
        cursor.execute(
            "SELECT * FROM book WHERE id = ?",
            (book_id,)
        )
        result = cursor.fetchone()

    if result:
        print(f"\nID: {result[0]}")
        print(f"Title: {result[1]}")
        print(f"Author ID: {result[2]}")
        print(f"Quantity: {result[3]}")
    else:
        print("No book found with that ID.")


def view_all_books():
    """Display the title, author name, and country of every book
    using an INNER JOIN."""
    with closing(sqlite3.connect('ebookstore.db')) as conn:
        cursor = conn.cursor()
        # Join book and author tables on the matching author ID
        cursor.execute("""
            SELECT book.title, author.name, author.country
            FROM book
            INNER JOIN author ON book.authorID = author.id
        """)
        results = cursor.fetchall()

    print("\nDetails")
    print("-" * 50)
    for title, name, country in results:
        print(f"Title: {title}")
        print(f"Author's Name: {name}")
        print(f"Author's Country: {country}")
        print("-" * 50)


def main():
    """Display the menu and run the program until the user
    chooses to exit."""
    setup_database()

    while True:
        print("""
1. Enter book
2. Update book
3. Delete book
4. Search books
5. View details of all books
0. Exit
""")
        choice = input("Enter your choice: ")

        if choice == "1":
            enter_book()
        elif choice == "2":
            update_book()
        elif choice == "3":
            delete_book()
        elif choice == "4":
            search_books()
        elif choice == "5":
            view_all_books()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")


# ------ Unit Tests ------
class TestIsValidId(unittest.TestCase):
    def test_valid_id_returns_true(self):
        result = is_valid_id("3001")
        self.assertEqual(result, True)

    def test_wrong_length_returns_false(self):
        result = is_valid_id("300")
        self.assertEqual(result, False)

    def test_non_digit_returns_false(self):
        result = is_valid_id("abc")
        self.assertEqual(result, False)


if __name__ == "__main__":
    main()
