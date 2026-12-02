class User:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class Seller(User):
    def sell(self):
        print(self.get_name(), "can sell products")


class PremiumSeller(Seller):
    def benefits(self):
        print(self.get_name(), "gets premium benefits")


p = PremiumSeller("Shivam")
p.sell()
p.benefits()