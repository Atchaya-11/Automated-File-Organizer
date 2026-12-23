import os
import shutil
from pathlib import Path

# 1. Set the folder to organize
TARGET_FOLDER = Path.home() / "Downloads"

# 2. Define file categories
FILE_CATEGORIES = {
    "Documents": [
        ".pdf", ".doc", ".docx", ".txt", ".ppt",
        ".pptx", ".xls", ".xlsx", ".csv"
    ],

    "Images": [
        ".jpg", ".jpeg", ".png", ".gif",
        ".bmp", ".svg", ".webp"
    ],

    "Videos": [
        ".mp4", ".mkv", ".avi", ".mov", ".wmv"
    ],

    "Archives": [
        ".zip", ".rar", ".7z", ".tar", ".gz"
    ],

    "Code": [
        ".py", ".java", ".c", ".cpp", ".html",
        ".css", ".js", ".json"
    ]
}


# 3. Find the category of a file
def get_category(file_extension):

    for category, extensions in FILE_CATEGORIES.items():

        if file_extension.lower() in extensions:
            return category

    return "Others"


# 4. Handle duplicate file names
def get_unique_path(destination):

    if not destination.exists():
        return destination

    folder = destination.parent
    name = destination.stem
    extension = destination.suffix

    counter = 1

    while True:

        new_name = f"{name}_{counter}{extension}"
        new_path = folder / new_name

        if not new_path.exists():
            return new_path

        counter += 1


# 5. Organize files
def organize_files():

    total_files = 0
    moved_files = 0
    skipped_files = 0

    print("\n===================================")
    print(" AUTOMATED FILE ORGANIZER")
    print("===================================\n")

    # Check whether folder exists
    if not TARGET_FOLDER.exists():

        print("Error: Target folder does not exist!")
        return

    try:

        with os.scandir(TARGET_FOLDER) as entries:

            for entry in entries:

                if not entry.is_file():
                    continue

                file_path = Path(entry.path)

                # Avoid moving the organizer script itself
                if file_path.resolve() == Path(__file__).resolve():
                    continue

                total_files += 1

                try:

                    # Get file extension
                    extension = file_path.suffix.lower()

                    # Identify category
                    category = get_category(extension)

                    # Create category folder
                    category_folder = TARGET_FOLDER / category
                    category_folder.mkdir(
                        parents=True,
                        exist_ok=True
                    )

                    # Create destination path
                    destination = category_folder / file_path.name

                    # Handle duplicate names
                    destination = get_unique_path(destination)

                    # Move file
                    shutil.move(
                        str(file_path),
                        str(destination)
                    )

                    moved_files += 1

                    print(
                        f"[MOVED] {file_path.name} "
                        f"--> {category}/"
                    )

                except PermissionError:

                    skipped_files += 1

                    print(
                        f"[PERMISSION DENIED] "
                        f"{file_path.name}"
                    )

                except FileExistsError:

                    skipped_files += 1

                    print(
                        f"[FILE EXISTS] {file_path.name}"
                    )

                except OSError as error:

                    skipped_files += 1

                    print(
                        f"[ERROR] {file_path.name}: {error}"
                    )

    except PermissionError:

        print("Permission denied: Cannot access this folder.")
        return

    except OSError as error:

        print(f"Folder error: {error}")
        return

    # 6. Display execution summary
    print("\n===================================")
    print("       EXECUTION SUMMARY")
    print("===================================")

    print(f"Total files found : {total_files}")
    print(f"Files moved       : {moved_files}")
    print(f"Files skipped     : {skipped_files}")

    print("===================================")
    print(" File organization completed!")
    print("===================================")


# 7. Main function
if __name__ == "__main__":

    organize_files()