import shutil
import os

# Path to the file you want to copy
source_file = r"C:\Program Files\Chaos\V-Ray\Swarm 2\nssm.exe"

# The parent folder whose entire tree you want to target
target_root = r"\\192.168.68.239\Common Folder (Revit)"

# Number of copies you want in each subfolder
copies = 5  # adjust as needed

# Toggle between "copy" and "delete"
mode = "copy"   # change to "delete" when you want to remove the files

# Walk through all subfolders recursively
for root, dirs, files in os.walk(target_root):
    for d in dirs:
        folder_path = os.path.join(root, d)
        if mode == "copy":
            for i in range(1, copies + 1):
                target_file = os.path.join(
                    folder_path,
                    f"{i}_{os.path.basename(source_file)}"
                )
                shutil.copy(source_file, target_file)
            print(f"Copied {copies} copies to {folder_path}")
        elif mode == "delete":
            for i in range(1, copies + 1):
                target_file = os.path.join(
                    folder_path,
                    f"{i}_{os.path.basename(source_file)}"
                )
                if os.path.exists(target_file):
                    os.remove(target_file)
            print(f"Deleted {copies} copies from {folder_path}")
