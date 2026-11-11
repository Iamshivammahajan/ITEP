class Book:
    def __init__(self):
        self.title = None
        self.author = None
        self.price = None

    def set_title(self, title):
        self.title = title

    def set_author(self, author):
        self.author = author

    def set_price(self, price):
        self.price = price

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)


b1 = Book()

b1.set_title("Python Programming")
b1.set_author("Guido van Rossum")
b1.set_price(500)

b1.display()