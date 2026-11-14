
class Order:
    def __init__(self, tableNumber):
        self.tableNumber = tableNumber
        self.items = []

    def addItem(self, name, price):
        if price > 0:
            self.items.append((name, price))
            print(name, "added")

    def removeItem(self, name):
        for item in self.items:
            if item[0] == name:
                self.items.remove(item)
                print(name, "removed")
                return
        print("Item not found")

    def totalBill(self):
        total = 0

        for item in self.items:
            total += item[1]

        return total

    @staticmethod
    def serviceTax(amount):
        return amount * 0.05

    def display(self):
        print("Table Number:", self.tableNumber)
        print("Ordered Items:", self.items)
        print("Total Bill:", self.totalBill())
        print("Service Tax:", Order.serviceTax(self.totalBill()))
        print("Final Bill:", self.totalBill() + Order.serviceTax(self.totalBill()))


o = Order(5)

o.addItem("Pizza", 250)
o.addItem("Burger", 120)
o.addItem("Coffee", 80)

o.removeItem("Burger")

o.display()