class Book:
    def __init__(self, author, bookName, pageAmount):
        self._author = author
        self.bookName = bookName
        self.__pageAmount = pageAmount
        
    def get_page_amount(self):
        return self.__pageAmount
        
    def __display_pages(self):
        return self.__pageAmount

my_book = Book("ვაჟა-ფშაველა", "გველისმჭამელი", 120)

print(my_book._author)
print(my_book.get_page_amount())
print(my_book._Book__pageAmount)
print(my_book._Book__display_pages())