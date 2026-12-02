from abc import ABC, abstractmethod

class Authentication(ABC):
    @abstractmethod
    def login(self):
        pass


class OTPAuth(Authentication):
    def login(self):
        print("Login using OTP")


class GoogleAuth(Authentication):
    def login(self):
        print("Login using Google")


class FacebookAuth(Authentication):
    def login(self):
        print("Login using Facebook")


methods = [OTPAuth(), GoogleAuth(), FacebookAuth()]

for m in methods:
    m.login()