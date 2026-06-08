# 📚 shelf-track

> *A command-line bookstore inventory manager built with Python and SQLite.*


## 🌟 Highlights

- Full CRUD operations — add, update, delete, and search books with ease
- Relational database design with a `book` and `author` table linked by a foreign key
- View complete book details across both tables using an INNER JOIN
- Robust input validation and friendly error handling — no crashes on bad input
- Enforced data integrity with foreign key constraints turned on


## ℹ️ Overview

shelf-track is a menu-driven inventory application designed for a bookstore clerk to manage their stock. It allows the clerk to enter new books, update existing records, remove books, search the database, and view a clean, formatted list of every book alongside its author and country.

The project was built as a capstone to demonstrate practical Python and SQL skills, with a focus on writing maintainable, professional-grade code. It applies best practices throughout: modular functions, parameterised queries to prevent SQL injection, context managers for safe connection handling, and clear documentation.


### ✍️ Authors

Created by Ni Ni as part of the USF AI Engineering Bootcamp.

Find me on GitHub: [ninitwin4](https://github.com/ninitwin4)


## 🚀 Usage

Run the program from your terminal and follow the on-screen menu:

```bash
python shelf_track.py
```

```
1. Enter book
2. Update book
3. Delete book
4. Search books
5. View details of all books
0. Exit
```

Selecting an option walks the clerk through each task. For example, "View details of all books" displays a formatted summary:

```
Title: A Tale of Two Cities
Author's Name: Charles Dickens
Author's Country: England
```


## ⬇️ Installation

shelf-track uses only Python's standard library, so there are no external packages to install.

**Requirements:**
- Python 3.6 or higher
- The `sqlite3` and `contextlib` modules (both included with Python)

Clone the repository and run the program:

```bash
git clone https://github.com/ninitwin4/shelf-track.git
cd shelf-track
python shelf_track.py
```

The `ebookstore.db` database file is created automatically the first time you run the program.


## 💭 Future Enhancement

- Add an "Enter author" menu option so new authors can be added directly, rather than relying on a fixed set of existing authors.
- Allow searching by title or author name, not just by book ID.
- Add a quantity-based low-stock report to help the clerk reorder books.
