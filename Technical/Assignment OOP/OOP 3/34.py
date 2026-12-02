from abc import ABC, abstractmethod

class Messaging(ABC):
    @abstractmethod
    def send_message(self, message):
        pass


class WhatsApp(Messaging):
    def send_message(self, message):
        print("WhatsApp:", message)


class Telegram(Messaging):
    def send_message(self, message):
        print("Telegram:", message)


class Signal(Messaging):
    def send_message(self, message):
        print("Signal:", message)


apps = [WhatsApp(), Telegram(), Signal()]

for app in apps:
    app.send_message("Hello!")