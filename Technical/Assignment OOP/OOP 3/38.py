from abc import ABC, abstractmethod

class Compression(ABC):
    def __init__(self, filename):
        self.__filename = filename

    def get_filename(self):
        return self.__filename

    @abstractmethod
    def compress(self):
        pass


class ZIPCompression(Compression):
    def compress(self):
        print(self.get_filename(), "Compressed into ZIP")


class RARCompression(Compression):
    def compress(self):
        print(self.get_filename(), "Compressed into RAR")


files = [ZIPCompression("data.txt"), RARCompression("image.png")]

for f in files:
    f.compress()