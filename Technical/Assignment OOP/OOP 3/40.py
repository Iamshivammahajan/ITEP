from abc import ABC, abstractmethod

class Chatbot(ABC):
    @abstractmethod
    def reply(self, message):
        pass


class SupportBot(Chatbot):
    def reply(self, message):
        print("Support Bot:", "How can I help you?")


class SalesBot(Chatbot):
    def reply(self, message):
        print("Sales Bot:", "Check our latest offers!")


bots = [SupportBot(), SalesBot()]

for b in bots:
    b.reply("Hello")