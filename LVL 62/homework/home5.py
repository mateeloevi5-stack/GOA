class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


class EBook(Book):
    def __init__(self, title, author, file_size, file_format="PDF"):
        super().__init__(title, author)
        self.file_size = file_size
        self.file_format = file_format


e = EBook("ვეფხისტყაოსანი", "შოთა რუსთაველი", 5, "EPUB")
print(e.title, e.author, e.file_size, e.file_format)