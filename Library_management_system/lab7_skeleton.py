# Simple Library Management System

books = [
    'The Great Gatsby', 
    'To Kill a Mockingbird', 
    '1984', 
    'Pride and Prejudice', 
    'Moby Dick', 
    'The Catcher in the Rye', 
    'The Hobbit', 
    'Brave New World', 
    'The Lord of the Rings', 
    'Fahrenheit 451', 
    'The Alchemist', 
    'Crime and Punishment', 
    'Linear Algebra Done Right', 
]

authors = [
    'F. Scott Fitzgerald', 
    'Harper Lee', 
    'George Orwell', 
    'Jane Austen', 
    'Herman Melville', 
    'J.D. Salinger', 
    'J.R.R. Tolkien', 
    'Aldous Huxley', 
    'J.R.R. Tolkien', 
    'Ray Bradbury', 
    'Paulo Coelho', 
    'Fyodor Dostoevsky', 
    'Sheldon Axler', 
]

availability = [
    True, 
    True, 
    True, 
    True, 
    True, 
    True, 
    True, 
    True,
    True, 
    True, 
    True, 
    True, 
    False,
]

borrowers = [
    None, 
    None, 
    None, 
    None, 
    None, 
    None, 
    None, 
    None,
    None, 
    None, 
    None, 
    None,
    'Tom', 
]

history = [
    [], 
    [], 
    [], 
    [], 
    [], 
    [], 
    [], 
    [], 
    [], 
    [], 
    [], 
    [], 
    ['Tom'], 
]

users = [
    'Tom', 
]

user_borrow_books = [
    ['Linear Algebra Done Right'], 
]


# Functions

def add_book(title, author):
    """
    Adds a new book to the library.

    Parameters:
    - title (str): The title of the book.
    - author (str): The author of the book.
    """
    # TODO: Task 1
    for current_book in books:
        if current_book==title:
            print(f"Book '{title}' already exists in the library.")
            break
    else:
            books.append(title)
            authors.append(author)
            availability.append(True)
            borrowers.append(None)
            history.append([])
            print(f"Book '{title}' added to the library.")

def remove_book(title):
    """
    Removes a book from the library.

    Parameters:
    - title (str): The title of the book.
    """
    # TODO: Task 1
    for i in range(len(books)):
        if books[i]==title:
            if availability[i]:
                books.pop(i)
                authors.pop(i)
                availability.pop(i)
                borrowers.pop(i)
                history.pop(i)
                print(f"Book '{title}' has been removed from the library.")
                break
            else:
                print(f"Cannot remove '{title}' as it is currently checked out.")
                break
    else:
        print(f"Book '{title}' does not exist in the library.")


def check_out_book(username, title):
    """
    Checks out a book to a user.

    Parameters:
    - username (str): The user's name.
    - title (str): The title of the book.
    """
    # TODO: Task 2
    for i in range(len(books)):
        if books[i]==title:
            if availability[i]:
                availability[i]=False
                borrowers[i]=username
                history[i].append(username)
                if not username in users:
                    users.append(username)
                    user_borrow_books.append([title])
                else:
                    m=users.index(username)
                    user_borrow_books[m].append(title)
                print(f"Book '{title}' has been checked out to user '{username}'.")
                break
            else:
                print(f"Book '{title}' is currently not available.")
                break
    else:
        print(f"Book '{title}' does not exist in the library.")





def return_book(username, title):
    """
    Returns a book from a user.

    Parameters:
    - username (str): The user's name.
    - title (str): The title of the book.
    """
    # TODO: Task 2
    for i in range(len(books)):
        if books[i]==title:
            if availability[i]:
                print(f"Book '{title}' is not currently checked out.")
                break
            else:
                if username in users:
                    if title in user_borrow_books[users.index(username)]:
                        availability[i]=True
                        borrowers[i]=None
                        user_borrow_books[users.index(username)].remove(title)
                        if user_borrow_books[users.index(username)]==[]:
                            user_borrow_books.pop(users.index(username))
                            users.remove(username)
                        print(f"Book '{title}' has been returned by user '{username}'. ")
                        break
                    else:
                        print(f"Book '{title}' is not checked out by user '{username}'.")
                        break
                else:
                    print(f"Book '{title}' is not checked out by user '{username}'.")
                    break
    else:
        print(f"Book '{title}' does not exist in the library.")

def search_books(keyword, check_avail):
    """
    Searches for books by keyword in the title.

    Parameters:
    - keyword (str): The keyword to search for.
    - check_avail (bool): Whether we only show available books
    """
    # TODO: Task 3
    key=keyword.lower()
    print(f"Search results:")
    if check_avail:
        count1=0
        for title in books:
            if key in title.lower() and availability[books.index(title)]:
                author=authors[books.index(title)]
                count1+=1
                print(f"- {title} by {author}")
        if count1==0:
            print(f"(No books found with the given keyword)")
    else:
        count2=0
        for title in books:
            if key in title.lower():
                author=authors[books.index(title)]
                count2+=1
                print(f"- {title} by {author}")
        if count2==0:
            print(f"(No books found with the given keyword)")

def view_borrowing_history(title):
    """
    Views the borrowing history of a book.

    Parameters:
    - title (str): The title of the book.
    """
    # TODO: Task 4
    if title in books:
        print(f"Borrowing history for '{title}':")
        if not history[books.index(title)]==[]:
            for i in range(len(history[books.index(title)])):
                print(f"{i+1}. {history[books.index(title)][i]}")
        else:
            print(f"No borrowing history for this book.")
    else:
        print(f"Book '{title}' does not exist in the library.")

def main():
    """
    Main function to run the library system.
    """
    while True:
        print("\nWelcome to the Simple Library Management System")
        print("Please choose an option:")
        print("1. Add a Book")
        print("2. Remove a Book")
        print("3. Check Out a Book")
        print("4. Return a Book")
        print("5. Search for Books")
        print("6. View Borrowing History")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ").strip()

        if choice == '1':
            title = input("Enter the book title: ").strip()
            author = input("Enter the author name: ").strip()
            add_book(title, author)
        elif choice == '2':
            title = input("Enter the book title to remove: ").strip()
            remove_book(title)
        elif choice == '3':
            username = input("Enter your username: ").strip()
            title = input("Enter the book title to check out: ").strip()
            check_out_book(username, title)
        elif choice == '4':
            username = input("Enter your username: ").strip()
            title = input("Enter the book title to return: ").strip()
            return_book(username, title)
        elif choice == '5':
            keyword = input("Enter a keyword to search for: ").strip()
            show_avail_response = input("List only the available books? (Y/N) ")
            check_avail = (show_avail_response.lower() == "y")
            search_books(keyword, check_avail)
        elif choice == '6':
            title = input("Enter the book title to view history: ").strip()
            view_borrowing_history(title)
        elif choice == '7':
            print("Thank you for using the library system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Entry point of the script
if __name__ == "__main__":
    main()
