from pathlib import Path

from fileOrganizerService import FileService


class Mainloop:
    @staticmethod
    def loop():
        menu = [
            "1. Size",
            "2. Extension",
            "3. Modification Time",
            "4. Exit",
        ]

        project_directory = Path(__file__).resolve().parent
        while True:
            user_entered_path = input("Enter folder path to organize: ").strip()
            user_entered_path = user_entered_path.strip("\"'")
            if not user_entered_path:
                print("Folder path cannot be empty.")
                continue

            entered_path = Path(user_entered_path).expanduser()
            if entered_path.is_absolute():
                candidate_paths = [entered_path]
            else:
                candidate_paths = [
                    Path.cwd() / entered_path,
                    project_directory / entered_path,
                ]

            folder_path = next(
                (path.resolve() for path in candidate_paths if path.is_dir()),
                None,
            )
            if folder_path is None:
                print(f"Folder not found or not a directory: {user_entered_path}")
                continue

            file_service = FileService(str(folder_path))
            break

        while True:
            for item in menu:
                print(item)

            choice = input("Enter sorting strategy method: ").strip()
            if choice == "4":
                print("Exiting program...")
                return
            if choice not in {"1", "2", "3"}:
                print("Invalid option. Must stay within bounds.")
                continue

            if choice == "1":
                file_service.organizeBySize()
                print("Organized files by size.")
            elif choice == "2":
                file_service.organizeByExtension()
                print("Organized files by extension.")
            else:
                file_service.organizeByModificationTime()
                print("Organized files by modification time.")