class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = int(year)

    @classmethod
    def from_string(cls, book_str):
        title, author, year = book_str.split(" - ")
        return cls(title, author, int(year))