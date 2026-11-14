from abc import ABC, abstractmethod
class test(ABC):
    @abstractmethod
    def say_hello(self):
        pass

    @classmethod
    @abstractmethod
    def greet(cls):
        print("Good Wishes")

    @staticmethod
    @abstractmethod
    def expression():
        print("I'm glad that you asked..")

class testIMPL(test):
    def say_hello(self):
        print("Hey, How are you?")

    @classmethod
    def greet(cls):
        print("Good wishes to you")

    @staticmethod
    def expression():
        print("I'm glad that you asked about me.")

obj = testIMPL()
obj.say_hello()
testIMPL.greet()
testIMPL.expression()