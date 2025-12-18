import os

folder = "test_files"

try:
    files = os.listdir(folder)
    for i, filename in enumerate(files, start=1):
        old_path = os.path.join(folder, filename)
        new_name = f"document_{i}.txt"
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)

    print("Files renamed successfully!")

except FileNotFoundError:
    print("Folder not found!")
except Exception as e:
    print("Error:", e)
