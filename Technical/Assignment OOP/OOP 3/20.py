class Character:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class Warrior(Character):
    def attack(self):
        print(self.get_name(), "attacks the enemy")


class SuperWarrior(Warrior):
    def special_power(self):
        print(self.get_name(), "uses special power")


s = SuperWarrior("Thor")
s.attack()
s.special_power()