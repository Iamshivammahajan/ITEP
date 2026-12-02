from abc import ABC, abstractmethod

class ATM(ABC):
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    @abstractmethod
    def withdraw(self, amount):
        pass


class SBIATM(ATM):
    def withdraw(self, amount):
        if 0 < amount <= self.get_balance():
            print("SBI Withdrawal Successful")
        else:
            print("Insufficient Balance")


class HDFCATM(ATM):
    def withdraw(self, amount):
        if 0 < amount <= self.get_balance():
            print("HDFC Withdrawal Successful")
        else:
            print("Insufficient Balance")


a = SBIATM(5000)
b = HDFCATM(10000)

a.withdraw(2000)
b.withdraw(3000)