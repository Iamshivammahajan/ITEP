
class Consumer:
    def __init__(self, consumer_id, units):
        self.consumer_id = consumer_id
        self.units = units

    def calculateBill(self):
        if self.units <= 100:
            return self.units * 3
        elif self.units <= 200:
            return (100 * 3) + (self.units - 100) * 5
        else:
            return (100 * 3) + (100 * 5) + (self.units - 200) * 7

    @staticmethod
    def surcharge(amount):
        return amount * 0.05

    def display(self):
        bill = self.calculateBill()
        extra = Consumer.surcharge(bill)

        print("Consumer ID:", self.consumer_id)
        print("Units Consumed:", self.units)
        print("Electricity Bill:", bill)
        print("Surcharge:", extra)
        print("Total Bill:", round(bill + extra, 2))


c = Consumer(101, 250)

c.display()