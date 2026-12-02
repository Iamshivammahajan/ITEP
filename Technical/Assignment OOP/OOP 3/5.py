class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deduct(self, amount):
        self.__balance -= amount


class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        if amount > 0 and self.get_balance() - amount >= 1000:
            self.deduct(amount)
            print("Withdrawal successful")
        else:
            print("Minimum balance required: 1000")


class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        if 0 < amount <= self.get_balance():
            self.deduct(amount)
            print("Withdrawal successful")
        else:
            print("Insufficient balance or invalid amount")


s = SavingsAccount(5000)
c = CurrentAccount(5000)

s.withdraw(2000)
c.withdraw(3000)

print(s.get_balance(), c.get_balance())