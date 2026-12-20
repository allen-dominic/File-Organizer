from abc import ABC, abstractmethod
from fileData import FileInfo

# Main Strategy class
class Strategy(ABC):
    @abstractmethod
    def sort(self, arr: list[FileInfo]):
        pass

#used by the client to set the strategy they wish to use and performing the strategy
class SortingContext:
    def __init__(self):
        self.sortingStrategy = None
    def setSortStrat(self, strat: Strategy):
        self.sortingStrategy = strat
    def performSort(self, ar):
        self.sortingStrategy.sort(ar)


# CONCRETE STRATEGIES

class SortByExtension(Strategy):
    def sort(self, arr: list[FileInfo]):
        """Sort FileInfo objects by extension, with extensionless files first."""
        if arr is None or len(arr) == 0:
            return
        arr.sort(key=lambda file: file.getFileExtension().lower())

class SortBySize(Strategy):
    def sort(self, arr: list[FileInfo]):
        """Sort FileInfo objects by file size, smallest first."""
        if arr is None or len(arr) == 0:
            return
        arr.sort(key=lambda file: file.getFileSize())


class SortByModificationTime(Strategy):
    def sort(self, arr: list[FileInfo]):
        """Sort FileInfo objects by modification time, oldest first."""
        if arr is None or len(arr) == 0:
            return
        arr.sort(key=lambda file: file.getModificationTime())