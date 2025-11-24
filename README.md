LIBRARY BOOKS MANAGEMENT SYSTEM

Project Overview:

    Library Book Management System made using python, designed to help users manage a small digital library.
    It allows users to add, search, view and sort books, while storing all data securely in a .json file.

Features:

    Users can add details such as Book Title, Author Name, Publication year and availability status.
    Users can display every book stored in the system.
    Search books by title or author. The keyword-based matching makes searching easy.
    Sort the collection of books based on Title, Author or the year of publication.
    All data is saved into library_books.json file..

Technologies/Tools used:

    Python
    JSON(for storing books and their information)
    OS module (to check if the .json file exists)

Steps to install and run the project:

    1. Make sure python is installed on your system.
    2. Clone the repository on your system by typing the following command in the terminal:
        git clone https://github.com/badalvit/library-management-system.git
    3. Enter this command in the terminal:
        python library.py
    4. Start using the program.

Instructions for testing:

    1. Use the "Add Book" option and enter sample data. For example, Title: Harry Potter, Author: J.K. Rowling, Year: 1997
    2. View all books by choosing "View Books" and verify if the details are same as what you added.
    3. Try to search for a books using a keyword from the title or author.
    4. Try sorting the books by title, author or year of publication.
    5. Check the library_books.json file in the project folder.