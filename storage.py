import json
from book import Book

class Storage:

    def __init__(self):
        
        self.filename = "books.json"

    def save_books(self, books):

        data = []

        for book in books:
            data.append(book.to_dict())

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)
        
    def load_books(self):

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            books = []

            for book_data in data:
                books.append(Book.from_dict(book_data))

            return books
        
        except (FileNotFoundError, json.JSONDecodeError):

            return []
