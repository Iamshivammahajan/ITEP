from abc import ABC, abstractmethod

class SmartDevice(ABC):
    def __init__(self):
        self.__status = False

    def turn_on(self):
        self.__status = True
        print("Device ON")

    def turn_off(self):
        self.__status = False
        print("Device OFF")


class SmartFan(SmartDevice):
    pass


class SmartLight(SmartDevice):
    pass


class SmartAC(SmartDevice):
    pass


devices = [SmartFan(), SmartLight(), SmartAC()]

for d in devices:
    d.turn_on()
    d.turn_off()