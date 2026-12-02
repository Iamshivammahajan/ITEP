from abc import ABC, abstractmethod

class CloudStorage(ABC):
    @abstractmethod
    def upload(self, file):
        pass

    @abstractmethod
    def download(self, file):
        pass


class GoogleDrive(CloudStorage):
    def upload(self, file):
        print(file, "Uploaded to Google Drive")

    def download(self, file):
        print(file, "Downloaded from Google Drive")


class Dropbox(CloudStorage):
    def upload(self, file):
        print(file, "Uploaded to Dropbox")

    def download(self, file):
        print(file, "Downloaded from Dropbox")


storage = [GoogleDrive(), Dropbox()]

for s in storage:
    s.upload("document.pdf")
    s.download("document.pdf")