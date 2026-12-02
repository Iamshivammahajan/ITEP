from abc import ABC, abstractmethod

class MediaPlayer(ABC):
    @abstractmethod
    def play(self):
        pass


class AudioPlayer(MediaPlayer):
    def play(self):
        print("Playing Audio")


class VideoPlayer(MediaPlayer):
    def play(self):
        print("Playing Video")


players = [AudioPlayer(), VideoPlayer()]

for p in players:
    p.play()