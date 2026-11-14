
class ATM:
    def __init__(self, acc_no, pin, balance):
        self.acc_no = acc_no
        self.pin = str(pin)
        self.balance = balance
        self.attempts = 0
        self.locked = False
        self.statement = []

    def login(self, pin):
        if self.locked:
            print("Account is locked")
            return False

        if self.pin == str(pin):
            self.attempts = 0
            print("Login successful")
            return True
        else:
            self.attempts += 1
            print("Wrong PIN")

            if self.attempts >= 3:
                self.locked = True
                print("Account locked after 3 attempts")

            return False

    def withdraw(self, amount):
        if self.locked:
            print("Account is locked")
        elif 0 < amount <= self.balance:
            self.balance -= amount
            self.statement.append("Withdraw: " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance or invalid amount")

    def deposit(self, amount):
        if self.locked:
            print("Account is locked")
        elif amount > 0:
            self.balance += amount
            self.statement.append("Deposit: " + str(amount))
            print("Deposit successful")

    def changePIN(self, oldPIN, newPIN):
        if self.locked:
            print("Account is locked")
        elif self.pin == str(oldPIN) and len(str(newPIN)) == 4 and str(newPIN).isdigit():
            self.pin = str(newPIN)
            print("PIN changed successfully")
        else:
            print("Invalid PIN")

    def miniStatement(self):
        print("Mini Statement:")
        for item in self.statement:
            print(item)
        print("Balance:", self.balance)


a = ATM(101, 1234, 10000)

if a.login(1234):
    a.deposit(2000)
    a.withdraw(3000)
    a.changePIN(1234, 5678)
    a.miniStatement()