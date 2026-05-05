import os
import shutil

# destination folder
DEST_FOLDER = "Benignfiles2"

if not os.path.exists(DEST_FOLDER):
    os.makedirs(DEST_FOLDER)

def recursive_walk(folder, max_files=1000):
    count = 0

    for root, dirs, files in os.walk(folder):
        for file in files:

            if file.lower().endswith(('.png', '.jpg', '.jpeg')):

                src = os.path.join(root, file)

                new_name = f"{count}_{file}"
                dst = os.path.join(DEST_FOLDER, new_name)

                try:
                    shutil.copy(src, dst)
                    print(f"Copied: {new_name}")
                    count += 1

                    if count >= max_files:
                        print("[INFO] Limit reached")
                        return

                except Exception as e:
                    print(f"[ERROR] {e}")

# change this path
SOURCE_FOLDER = "dataset_source_images"

recursive_walk(SOURCE_FOLDER)