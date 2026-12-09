import os
import re
import win32com.client

# === SETTINGS ===
src = r"\\192.168.68.239\Common Folder (Revit)"
use_source_as_dest = True           # toggle True/False
if use_source_as_dest:
    dest = src
else:
    dest = r"C:\\192.168.68.239\Archive"

copies = 10
include_folders = True
delete_shortcuts = False
link_all_to_one = True
master_target = r"\\192.168.68.239\Archive\I_AM_IMMORTAL.cmd"

shell = win32com.client.Dispatch("WScript.Shell")

def safe_name(name: str) -> str:
    """Replace invalid Windows filename characters with underscores."""
    return re.sub(r'[<>:"/\\|?%*]', '_', name)

if delete_shortcuts:
    for root, dirs, files in os.walk(dest):
        for file in files:
            if file.lower().endswith(".lnk"):
                shortcut_path = os.path.join(root, file)
                try:
                    os.remove(shortcut_path)
                    print(f"Deleted: {shortcut_path}")
                except Exception as e:
                    print(f"Could not delete {shortcut_path}: {e}")
    print("All shortcuts deleted from destination.")
else:
    os.makedirs(dest, exist_ok=True)

    for root, dirs, files in os.walk(src):
        rel_path = os.path.relpath(root, src)
        dest_folder = os.path.join(dest, rel_path)
        os.makedirs(dest_folder, exist_ok=True)

        # Handle files
        for file in files:
            target = master_target if link_all_to_one else os.path.join(root, file)
            base_name = safe_name(os.path.splitext(file)[0])
            for i in range(1, copies + 1):
                shortcut_path = os.path.join(dest_folder, f"{base_name}_copy{i}.lnk")
                try:
                    shortcut = shell.CreateShortcut(shortcut_path)
                    shortcut.TargetPath = target
                    shortcut.Save()
                    print(f"Created shortcut: {shortcut_path}")
                except Exception as e:
                    print(f"Failed to create shortcut {shortcut_path}: {e}")

        # Handle folders if enabled
        if include_folders:
            for folder in dirs:
                target = master_target if link_all_to_one else os.path.join(root, folder)
                safe_folder = safe_name(folder)
                for i in range(1, copies + 1):
                    shortcut_path = os.path.join(dest_folder, f"{safe_folder}_copy{i}.lnk")
                    try:
                        shortcut = shell.CreateShortcut(shortcut_path)
                        shortcut.TargetPath = target
                        shortcut.Save()
                        print(f"Created shortcut: {shortcut_path}")
                    except Exception as e:
                        print(f"Failed to create shortcut {shortcut_path}: {e}")

print("Operation complete.")
