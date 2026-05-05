import os
from flask import Flask, render_template, request
import numpy as np
from PIL import Image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from tensorflow.keras.preprocessing.image import img_to_array, load_img
from tensorflow.keras.models import load_model
import shutil

app = Flask(__name__)

APP_ROOT = os.path.dirname(os.path.abspath(__file__))

# Load model once
MalNet = load_model("malwaredetector.model")


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/scan')
def scan():
    return render_template('scan.html')


def predict(destination, F_name):

    path2 = os.path.join(APP_ROOT, "Testing_img_target")
    if not os.path.isdir(path2):
        os.mkdir(path2)

    filename_without_ext = os.path.splitext(F_name)[0]
    bmp_path = os.path.join(path2, filename_without_ext + ".bmp")

    if not F_name.lower().endswith((".bmp", ".png")):

        image = np.zeros((256, 256))

        with open(destination, "rb") as f:
            byte = f.read(1)
            i, p = 0, 0

            while byte != b"" and i < 256:
                try:
                    val = ord(byte)
                except:
                    byte = f.read(1)
                    continue

                image[i][p] = val % 256
                p += 1

                if p > 255:
                    p = 0
                    i += 1

                byte = f.read(1)

        img = Image.fromarray(image.astype('uint8'), 'L')
        img.save(bmp_path)

    else:
        shutil.copy(destination, bmp_path)

    image = load_img(bmp_path, target_size=(224, 224))
    image = img_to_array(image)
    image = preprocess_input(image)

    data = np.array([image], dtype="float32")

    print("[INFO] Predicting FILE...")

    predIdxs = MalNet.predict(data)
    predIdxs = np.argmax(predIdxs, axis=1)

    result = "Malware File" if predIdxs[0] else "Benign File"
    print(F_name + " is " + result)

    return predIdxs[0]


@app.route('/upload', methods=['POST'])
def upload():

    target = os.path.join(APP_ROOT, 'Temporary_loc')
    if not os.path.isdir(target):
        os.mkdir(target)

    file = request.files['file']

    filename = file.filename
    destination = os.path.join(target, filename)

    file.save(destination)

    ans = predict(destination, filename)

    if ans:
        return render_template("complete.html")
    else:
        return render_template("complete2.html")


if __name__ == '__main__':
    app.run(port=4555, debug=True)