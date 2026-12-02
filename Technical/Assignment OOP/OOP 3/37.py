from abc import ABC, abstractmethod

class Login(ABC):
    def __init__(self, username):
        self.__username = username

    def get_username(self):
        return self.__username

    @abstractmethod
    def login(self):
        pass


class GoogleLogin(Login):
    def login(self):
        print(self.get_username(), "Logged in using Google")


class GitHubLogin(Login):
    def login(self):
        print(self.get_username(), "Logged in using GitHub")


class LinkedInLogin(Login):
    def login(self):
        print(self.get_username(), "Logged in using LinkedIn")


users = [GoogleLogin("Shivam"), GitHubLogin("Rahul"),
         LinkedInLogin("Amit")]

for u in users:
    u.login()