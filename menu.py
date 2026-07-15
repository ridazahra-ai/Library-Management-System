from book import Book
from library import Library
from storage import Storage

def main():

    library = Library()
    storage = Storage()

    library.books = storage.load_books()

    while True:

        print("\n===== Library Management System =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Remove Book")        
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            title = input("\nEnter Title: ")
            author = input("Enter Author name: ")
            year = int(input("Enter Year: "))
            book = Book(title, author, year)

            book = Book(title, author, year)

            if library.add_book(book):
                storage.save_books(library.books)
                print("\nBook added successfully.")
            else:
                print("\nBook already exists.")

        elif choice == "2":

            books = library.display_books()

            if not books:
                print("\nNo book found.")
            else:
                for book in books:
                    print("-" * 40)
                    print(book)

        elif choice == "3":

            title = input("\nEnter Title: ")
            book = library.search_book(title)

            if book:
                print(book)
            else:
                print("\nBook not found.")

        elif choice == "4":

            title = input("\nEnter Title: ")

            if library.borrow_book(title):
                storage.save_books(library.books)
                print("\nBook borrowed successfully.")
            else:
                print("\nBook not found or already borrowed.")

        elif choice == "5":

            title = input("\nEnter Title: ")

            if library.return_book(title):
                storage.save_books(library.books)
                print("\nBook returned successfully.")
            else:
                print("\nBook not found or already available.")

        elif choice == "6":

            title = input("\nEnter Title: ")

            if library.remove_book(title):
                storage.save_books(library.books)
                print("\nBook removed successfully.")
            else:
                print("\nBook not found")

        elif choice == "7":

            storage.save_books(library.books)
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice. Please try again.")
        
main()
