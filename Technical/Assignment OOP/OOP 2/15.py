
class Player:
    count = 0
    players = []

    def __init__(self, name, role, runs):
        self.name = name
        self.role = role
        self.runs = runs

        Player.count += 1
        Player.players.append(self)

    def updateRuns(self, runs):
        if runs >= 0:
            self.runs += runs

    def display(self):
        print("Name:", self.name)
        print("Role:", self.role)
        print("Runs:", self.runs)

    @classmethod
    def highestScorer(cls):
        if cls.players:
            highest = max(cls.players, key=lambda p: p.runs)
            print("Highest Scorer:", highest.name)
            print("Runs:", highest.runs)
        else:
            print("No players available")


p1 = Player("Virat", "Batsman", 80)
p2 = Player("Rohit", "Batsman", 100)
p3 = Player("Bumrah", "Bowler", 20)

p1.updateRuns(30)

p1.display()
p2.display()
p3.display()

print("Total Players:", Player.count)

Player.highestScorer()