import os
import zipfile

def zip_self_source():
    # Get the folder where this script is located
    source_dir = os.path.dirname(os.path.abspath(__file__))
    # Name the zip file after the folder itself
    zip_name = os.path.basename(source_dir) + ".zip"
    zip_path = os.path.join(source_dir, zip_name)

    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(source_dir):
            for file in files:
                # Skip the zip file itself to avoid recursion
                if file == zip_name:
                    continue
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, source_dir)
                zipf.write(file_path, arcname)

    print(f"Created zip: {zip_path}")

if __name__ == "__main__":
    zip_self_source()
