class LibraryItem:
    def __init__(self, title):
        self.__title = title
        self.__available = True

    def borrow(self):
        if self.__available:
            self.__available = False
            print(self.__title, "Borrowed")
        else:
            print(self.__title, "Not Available")


class Book(LibraryItem):
    pass


class Magazine(LibraryItem):
    pass


class Newspaper(LibraryItem):
    pass


items = [Book("Python"), Magazine("Tech"), Newspaper("Times")]

for item in items:
    item.borrow()