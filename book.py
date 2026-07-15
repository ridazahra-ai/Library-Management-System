class Book:

    def __init__(self, title, author, year, available=True):

        self.title = title
        self.author = author
        self.year = year
        self.available = available 

    def to_dict(self):

        return {
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "available": self.available
        }
    
    @classmethod
    def from_dict(cls, data):

        return cls(
            data["title"],
            data["author"],
            data["year"],
            data["available"]
        )
    
    def __str__(self):
        
        return (
            f"title: {self.title}\n"
            f"author: {self.author}\n"
            f"year: {self.year}\n"
            f"available: {self.available}"
        )
