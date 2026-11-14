
class BankAccount:
    interest_rate = 5
    min_balance = 1000

    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited")

    def withdraw(self, amount):
        if amount > 0 and self.balance - amount >= BankAccount.min_balance:
            self.balance -= amount
            print("Amount withdrawn")
        else:
            print("Insufficient balance or invalid amount")

    def display(self):
        print("Account Number:", self.acc_no)
        print("Holder Name:", self.name)
        print("Balance:", self.balance)
        print("Interest Rate:", BankAccount.interest_rate, "%")

    @staticmethod
    def validateBalance(balance):
        return balance >= 1000


a = BankAccount(101, "Rahul", 5000)

a.deposit(2000)
a.withdraw(1000)

a.display()

print("Valid Minimum Balance:", BankAccount.validateBalance(a.balance))