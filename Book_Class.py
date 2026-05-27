import Model

class ISBN_UNIQUE_ERROR (Exception):
    pass
class BOOK_NOT_FOUND (Exception):
    pass

class Book:
    def __init__(self, isbn, title, author, price, pages) -> None:
        self.isbn = isbn
        self.title = title
        self.author = author
        self.price = price
        self.pages = pages
        try:    
            Model.insert(self.__dict__)
        except(Model.ISBN_UNIQUE_ERROR):
            raise ISBN_UNIQUE_ERROR('ISBN musb be unique!')

    @staticmethod
    def bookslist ():
        return Model.bookslist()

    @staticmethod
    def find (isbn):
        try:
            return Model.find(isbn)
        except(Model.BOOK_NOT_FOUND):
            raise BOOK_NOT_FOUND

    @staticmethod
    def delete(isbn):
        try:
            Model.delete(isbn)
        except(Model.BOOK_NOT_FOUND):
            raise BOOK_NOT_FOUND

    @staticmethod
    def update(isbn, edit):
        try:
            Model.update(isbn, edit)
        except(Model.ISBN_UNIQUE_ERROR):
            raise ISBN_UNIQUE_ERROR

    # @property
    # def isbn(self):
    #     return self.isbn
    # @isbn.setter
    # def isbn(self, value):
    #     if len(str(value)) == 8:
    #         self.isbn = value
    #     else:
    #         raise ISBN_LENGTH_ERROR("ISBN must be 8 digit!")