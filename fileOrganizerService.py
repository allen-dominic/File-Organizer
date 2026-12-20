import os
import shutil

#Callable not used at runtime and is a type hint as to what that function parameter should hold and what the function returns.
from collections.abc import Callable

from datetime import datetime

import folderRepository, strategy
from fileData import FileInfo


#prepopulate
class FileService:
    SMALL_FILE_LIMIT = 1024 * 1024 #1 MB
    MEDIUM_FILE_LIMIT = 100 * 1024 * 1024 # 100 MB

    def __init__(self, userEnteredPath):
        self.path = userEnteredPath
        self.repo = folderRepository.FolderRepository(self.path)
        self.strat = strategy.SortingContext()
        self.repo.populateRepo()

    def menu(self):
        print("1. Set new file path")
        print("Organization tools: ")
        print("2. By Extension")
        print("3. By File size")
        print("4. By Modification Time")
        print("5. EXIT")

    def rename_file(self, fileName):
        was_found = False
        for file in os.listdir(self.path):
            old_path = os.path.join(self.path, file)
            if file == fileName and os.path.isfile(old_path):
                newName = str(input("File found! Enter new file name: "))
                new_path = os.path.join(self.path, newName)  # destination
                os.rename(old_path, new_path)
                was_found = True  # lets us know we have completed the task and we can print success message
                break
            else:
                continue
        if was_found == True:
            print("Name was successfully changed!")
        else:
            print("File not found in folder.")

    def _move_files_into(self, destination_for_file: Callable[[FileInfo], str]) -> None:
        for file_info in self.repo.files:
            source_path = file_info.getFilePath()
            destination_folder = os.path.join(self.path, destination_for_file(file_info)) #file path we want to send the file to

            os.makedirs(destination_folder, exist_ok=True) #create directory is one doesn't exist
            destination_path = os.path.join(destination_folder, file_info.getFileName()) #join file into the correct file path

            if os.path.abspath(source_path) != os.path.abspath(destination_path): #checks if the file that I want to move is already in the correct path
                original_path = destination_path
                suffix = 1
                while os.path.lexists(destination_path): #while a certain file name exists, change the suffix
                    name, extension = os.path.splitext(original_path)
                    destination_path = f"{name} ({suffix}){extension}"
                    suffix += 1
                shutil.move(source_path, destination_path)

            file_info.fileData["name"] = os.path.basename(destination_path)
            file_info.fileData["path"] = destination_path

    def organizeByExtension(self):
        self.strat.setSortStrat(strategy.SortByExtension())
        self.strat.performSort(self.repo.files)
        self._move_files_into(
            lambda file_info: file_info.getFileExtension().lower() or "no_extension"
        )

    def organizeBySize(self):
        self.strat.setSortStrat(strategy.SortBySize())
        self.strat.performSort(self.repo.files)
        self._move_files_into(self._size_folder)

    def _size_folder(self, file_info: FileInfo) -> str:
        file_size = file_info.getFileSize()
        if file_size < self.SMALL_FILE_LIMIT:
            return "small"
        if file_size < self.MEDIUM_FILE_LIMIT:
            return "medium"
        return "large"

    def organizeByModificationTime(self):
        self.strat.setSortStrat(strategy.SortByModificationTime())
        self.strat.performSort(self.repo.files)
        self._move_files_into(
            lambda file_info: datetime.fromtimestamp(
                file_info.getModificationTime()
            ).strftime("%Y-%m-%d")
        )