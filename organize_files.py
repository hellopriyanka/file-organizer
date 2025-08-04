import os
source_folder = r"C:\Users\psyal\Downloads"

for filename in os.listdir(source_folder):
    print(filename)

    # Define file type categories
    file_types = {
        "Documents": [".pdf", ".docx", ".txt"],
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Spreadsheets": [".xlsx", ".xls", ".csv"],
        "Videos": [".mp4", ".mov", ".avi"],
        "Zips": [".zip", ".rar"],
        "Scripts": [".py", ".js", ".sh"]
    }
import shutil

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    if os.path.isfile(file_path):
        file_ext = os.path.splitext(filename)[1]

        moved = False
        for folder_name, extensions in file_types.items():
            if file_ext.lower() in extensions:
                destination_folder = os.path.join(source_folder, folder_name)
                os.makedirs(destination_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(destination_folder, filename))
                print(f"Moved {filename} to {folder_name}/")
                moved = True
                break

        if not moved:
            # Move unknown file types into 'Others'
            other_folder = os.path.join(source_folder, "Others")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(other_folder, filename))
            print(f"Moved {filename} to Others/")

