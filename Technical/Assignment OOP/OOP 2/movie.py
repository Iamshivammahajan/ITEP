
class Movie:
    def __init__(self, name, totalSeats):
        self.name = name
        self.totalSeats = totalSeats
        self.availableSeats = totalSeats

    def bookTickets(self, seats):
        if 0 < seats <= self.availableSeats:
            self.availableSeats -= seats
            print("Tickets booked successfully")
        else:
            print("Not enough seats available")

    def cancelTickets(self, seats):
        if 0 < seats <= self.totalSeats - self.availableSeats:
            self.availableSeats += seats
            print("Tickets cancelled successfully")
        else:
            print("Invalid cancellation")

    def display(self):
        print("Movie:", self.name)
        print("Total Seats:", self.totalSeats)
        print("Available Seats:", self.availableSeats)


m = Movie("Avengers", 100)

m.bookTickets(5)
m.display()

m.cancelTickets(2)
m.display()