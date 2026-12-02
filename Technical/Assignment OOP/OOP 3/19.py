class Phone:
    def __init__(self, brand):
        self.__brand = brand

    def get_brand(self):
        return self.__brand


class Smartphone(Phone):
    def internet(self):
        print(self.get_brand(), "supports internet")


class AndroidPhone(Smartphone):
    def features(self):
        print("Android supports Play Store")


a = AndroidPhone("Samsung")
a.internet()
a.features()