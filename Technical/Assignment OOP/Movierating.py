class Movie:
    def __init__(self):
        self.name = None
        self.genre = None
        self.rating = 0

    def set_name(self, name):
        self.name = name

    def set_genre(self, genre):
        self.genre = genre

    def set_rating(self, rating):
        self.rating = rating

    def isHit(self):
        return self.rating >= 8.0


m1 = Movie()

m1.set_name("3 Idiots")
m1.set_genre("Comedy")
m1.set_rating(8.5)

print("Movie:", m1.name)
print("Genre:", m1.genre)
print("Rating:", m1.rating)
print("Is Hit:", m1.isHit())