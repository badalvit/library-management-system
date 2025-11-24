import json
import os

FILE_NAME = "library_books.json"

# ------------------ Load Data ------------------
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

# ------------------ Save Data ------------------
def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

# ------------------ Add Book ------------------
def add_book(data):
    print("\n--- Add New Book ---")
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    year = input("Enter published year: ")

    book_id = len(data) + 1
    data.append({
        "id": book_id,
        "title": title,
        "author": author,
        "year": year,
        "available": True
    })

    save_data(data)
    print("Book added successfully!\n")

# ------------------ View Books ------------------
def view_books(data):
    print("\n--- All Books ---")
    if not data:
        print("No books found.\n")
        return

    for book in data:
        status = "Available" if book["available"] else "Not available"
        print(f"{book['id']}. {book['title']} - {book['author']} ({book['year']}) [{status}]")
    print()

# ------------------ Search Books ------------------
def search_books(data):
    print("\n--- Search Books ---")
    keyword = input("Enter title/author keyword: ").lower()

    found = [book for book in data
             if keyword in book['title'].lower() or keyword in book['author'].lower()]

    if found:
        print("\nResults:")
        for book in found:
            print(f"{book['id']}. {book['title']} - {book['author']}")
    else:
        print("No books found.")
    print()

# ------------------ Sort Books ------------------
def sort_books(data):
    print("\n--- Sort Books ---")
    print("1. Sort by Title")
    print("2. Sort by Author")
    print("3. Sort by Year")

    choice = input("Choose option: ")

    if choice == "1":
        sorted_data = sorted(data, key=lambda x: x['title'])
    elif choice == "2":
        sorted_data = sorted(data, key=lambda x: x['author'])
    elif choice == "3":
        sorted_data = sorted(data, key=lambda x: x['year'])
    else:
        print("Invalid option.\n")
        return

    print("\nSorted Books:")
    for book in sorted_data:
        print(f"{book['id']}. {book['title']} - {book['author']} ({book['year']})")
    print()

# ------------------ Main Menu ------------------
def main():
    data = load_data()

    while True:
        print("==== Library Book Management System ====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Sort Books")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            add_book(data)
        elif choice == "2":
            view_books(data)
        elif choice == "3":
            search_books(data)
        elif choice == "4":
            sort_books(data)
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")


main()