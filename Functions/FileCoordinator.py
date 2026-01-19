import os
import shutil

def organize_files(directory):
    # Ensure the directory exists
    if not os.path.isdir(directory):
        print("Directory does not exist.")
        return

    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        # Split file extension
        name, extension = os.path.splitext(filename)

        # Skip files without extension
        if not extension:
            continue

        # Remove the dot and lowercase the extension
        extension = extension[1:].lower()
        folder_path = os.path.join(directory, extension)

        # Create folder if it doesn't exist
        os.makedirs(folder_path, exist_ok=True)

        # Move file
        shutil.move(file_path, os.path.join(folder_path, filename))

    print("Files organized successfully.")

if __name__ == "__main__":
    target_directory = input("Enter the directory path to organize: ").strip()
    organize_files(target_directory)
