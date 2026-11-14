
class Book:
    count = 0

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True
        Book.count += 1

    def issueBook(self):
        if self.available:
            self.available = False
            print("Book issued successfully")
        else:
            print("Book already issued")

    def returnBook(self):
        if not self.available:
            self.available = True
            print("Book returned successfully")
        else:
            print("Book is already available")

    def display(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Available:", self.available)
        print("Total Books:", Book.count)


b1 = Book(101, "Python", "John")

b1.display()
b1.issueBook()
b1.issueBook()
b1.returnBook()
b1.display()