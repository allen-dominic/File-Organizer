import os
from fileData import FileInfo

#populates with the file path entered by user
class FolderRepository:
    def __init__(self, user_entered_path: str):
        self.path = user_entered_path
        self.files: list[FileInfo] = []

    def populateRepo(self) -> None:
        files = []
        for filename in os.listdir(self.path):
            file_info = FileInfo()
            file_path = os.path.join(self.path, filename)
            if not os.path.isfile(file_path):
                continue

            file_extension = os.path.splitext(filename)[1].lower().strip('.')
            file_info.fileData["name"] = filename
            file_info.fileData["path"] = file_path
            file_info.fileData["extension"] = file_extension
            file_info.fileData["size"] = os.path.getsize(file_path)
            file_info.fileData["mod_time"] = os.path.getmtime(file_path)
            files.append(file_info)

        self.files = files

    def printFileNames(self) -> None:
        for file_info in self.files:
            print(file_info.getFileName())

    def findFile(self, key: str) -> int: #not needed but will keep incase of utilization later on
        for idx, file_info in enumerate(self.files):
            if file_info.getFileName() == key:
                return idx
        return -1
