class Player:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class CricketPlayer(Player):
    def cricket(self):
        print(self.get_name(), "plays cricket")


class Captain(CricketPlayer):
    def lead_team(self):
        print(self.get_name(), "leads the team")


c = Captain("Rohit")

c.cricket()
c.lead_team()