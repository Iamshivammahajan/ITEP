class Device:
    def __init__(self, brand):
        self.__brand = brand

    def get_brand(self):
        return self.__brand


class SmartDevice(Device):
    def connect_wifi(self):
        print("WiFi Connected")


class SmartTV(SmartDevice):
    def watch(self):
        print(self.get_brand(), "TV is playing")


tv = SmartTV("Samsung")
tv.connect_wifi()
tv.watch()