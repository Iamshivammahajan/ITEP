
class Flight:
    def __init__(self, flightNumber, totalSeats):
        self.flightNumber = flightNumber
        self.totalSeats = totalSeats
        self.bookedSeats = 0

    def bookTicket(self, seats):
        if 0 < seats <= self.totalSeats - self.bookedSeats:
            self.bookedSeats += seats
            print("Ticket booked successfully")
        else:
            print("Seats not available")

    def cancelTicket(self, seats):
        if 0 < seats <= self.bookedSeats:
            self.bookedSeats -= seats
            print("Ticket cancelled successfully")
        else:
            print("Invalid cancellation")

    def display(self):
        print("Flight Number:", self.flightNumber)
        print("Total Seats:", self.totalSeats)
        print("Booked Seats:", self.bookedSeats)
        print("Available Seats:", self.totalSeats - self.bookedSeats)


f = Flight("AI101", 150)

f.bookTicket(5)
f.display()

f.cancelTicket(2)
f.display()