class Library:

    def __init__(self):
        self.books = []

    def add_book(self, book):

        if self.search_book(book.title):
            return False

        self.books.append(book)
        return True
    
    def search_book(self, title):

        for existing_book in self.books:

            if existing_book.title.lower() == title.lower():
                return existing_book
            
        return None
    
    def remove_book(self, title):

        existing_book = self.search_book(title)

        if existing_book:
            self.books.remove(existing_book)
            return True
        
        else:
            return False
        
    def display_books(self):

        return self.books
    
    def borrow_book(self, title):

        existing_book = self.search_book(title)

        if existing_book and existing_book.available:
            existing_book.available = False
            return True
        
        else:
            return False
        
    def return_book(self, title):

        existing_book = self.search_book(title)

        if existing_book and not existing_book.available:
            existing_book.available = True
            return True

        return False
