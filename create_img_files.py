import numpy as np
from PIL import Image
import os

SOURCE_FOLDER = "Benignfiles2"
DEST_256 = "image256"
DEST_36 = "image36"

os.makedirs(DEST_256, exist_ok=True)
os.makedirs(DEST_36, exist_ok=True)

for filename in os.listdir(SOURCE_FOLDER):

 file_path = os.path.join(SOURCE_FOLDER, filename)

try:
    with open(file_path, "rb") as f:
        byte_data = f.read()

    # convert bytes to integers
    byte_array = np.frombuffer(byte_data, dtype=np.uint8)

    # ensure size = 256x256
    if len(byte_array) < 256 * 256:
        byte_array = np.pad(byte_array, (0, 256*256 - len(byte_array)))
    else:
        byte_array = byte_array[:256*256]

    image = byte_array.reshape((256, 256))

    img = Image.fromarray(image, 'L')

    name = os.path.splitext(filename)[0]

    # save 256x256
    img.save(os.path.join(DEST_256, name + ".bmp"))

    # resize to 36x36
    img_small = img.resize((36, 36), Image.Resampling.LANCZOS)
    img_small.save(os.path.join(DEST_36, name + ".bmp"))

    print(f"[OK] {filename}")

except Exception as e:
    print(f"[ERROR] {filename}: {e}")

