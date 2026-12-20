# File Organizer

## What This Project Does

File Organizer is a command-line Python application that organizes the files directly inside a selected folder. You can choose one of three organization methods:

- **Extension:** Moves files into folders named after their file extension, such as `pdf`, `png`, or `txt`. Files without an extension are moved to `no_extension`.
- **Size:** Moves files into `small`, `medium`, or `large` folders:
  - `small`: Less than 1 MiB
  - `medium`: 1 MiB to less than 100 MiB
  - `large`: 100 MiB or larger
- **Modification time:** Moves files into folders named with their modification date in `YYYY-MM-DD` format.

The application processes only files in the top level of the selected directory. Existing subdirectories are not scanned or moved. If a destination file name already exists, the application creates a numbered copy name, such as `report (1).pdf`, instead of overwriting it.

> **Warning:** Running the organizer changes the selected folder by moving files. Back up important files or test the application with a copy of the folder first.

## What You Need

- Python 3.9 or newer
- A macOS, Linux, or Windows terminal
- No third-party Python packages

The standard-library modules used by the project include `os`, `shutil`, `datetime`, `pathlib`, `abc`, and `collections.abc`.

## How to Run the Project

1. Open a terminal.
2. Change to the project directory:

   ```bash
   cd /path/to/File-Organizer
   ```

3. Start the application:

   ```bash
   python3 main.py
   ```

4. Enter the folder to organize when prompted. You can enter either an absolute path or a path relative to the project directory or your current directory.

   ```text
   Enter folder path to organize: ./dummy_folder
   ```

5. Choose an organization method:

   ```text
   1. Size
   2. Extension
   3. Modification Time
   4. Exit
   ```

The menu remains open after each organization operation, so you can choose another method or exit with `4`.

## Project Files

| File | What it does | How it is used |
| --- | --- | --- |
| [`README.md`](README.md) | Documents the project's purpose, requirements, usage, and source files. | Read by users and GitHub when they open the repository. |
| [`main.py`](main.py) | Provides the application's entry point and starts the command-line loop. | Run with `python3 main.py`. |
| [`mainloop.py`](mainloop.py) | Displays the menu, validates the folder path, and dispatches the selected sorting operation. | Imported and called by `main.py`; creates a `FileService` for the chosen folder. |
| [`fileOrganizerService.py`](fileOrganizerService.py) | Coordinates file organization, size classification, duplicate-name handling, and file moves. | Instantiated by `mainloop.py` with the selected folder path. |
| [`folderRepository.py`](folderRepository.py) | Reads the top-level contents of a folder and stores each file as a `FileInfo` object. | Used by `FileService` during initialization to build the list of files to organize. |
| [`fileData.py`](fileData.py) | Defines the `FileInfo` data model and getters for a file's name, path, size, modification time, and extension. | Used by `FolderRepository`, `FileService`, and the sorting strategies. |
| [`strategy.py`](strategy.py) | Implements the Strategy pattern for sorting files by extension, size, or modification time. | Used by `FileService` to select and execute a sorting strategy before moving the files. |
| [`dummy_folder/`](dummy_folder/) | Contains sample files and folders for testing the organizer. | Enter `dummy_folder` as the folder path to try the application on test data. |
