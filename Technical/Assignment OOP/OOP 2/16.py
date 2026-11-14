
class Train:
    def __init__(self, trainNumber, totalSeats):
        self.trainNumber = trainNumber
        self.totalSeats = totalSeats
        self.bookedSeats = 0

    def reserveSeat(self, seats):
        if 0 < seats <= self.totalSeats - self.bookedSeats:
            self.bookedSeats += seats
            print("Seat reserved successfully")
        else:
            print("Seats not available")

    def cancelSeat(self, seats):
        if 0 < seats <= self.bookedSeats:
            self.bookedSeats -= seats
            print("Reservation cancelled")
        else:
            print("Invalid cancellation")

    def display(self):
        print("Train Number:", self.trainNumber)
        print("Total Seats:", self.totalSeats)
        print("Booked Seats:", self.bookedSeats)
        print("Available Seats:", self.totalSeats - self.bookedSeats)


t = Train(101, 100)

t.reserveSeat(5)
t.display()

t.cancelSeat(2)
t.display()