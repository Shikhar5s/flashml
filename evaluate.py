import os
import numpy as np
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from tensorflow.keras.models import load_model
from sklearn.metrics import f1_score, classification_report

# Load trained model
model = load_model("malwaredetector.model")

# Test dataset path
test_dir = "dataset/test"

y_true = []
y_pred = []

# MATCH YOUR FOLDER NAMES (lowercase)
classes = ["malware", "benign"]

print("Checking dataset...")

for label, cls in enumerate(classes):
    folder = os.path.join(test_dir, cls)

    if not os.path.exists(folder):
        print(f"[ERROR] Folder not found: {folder}")
        continue

    files = os.listdir(folder)
    print(f"{cls}: {len(files)} files")

    for file in files:
        path = os.path.join(folder, file)

        try:
            img = load_img(path, target_size=(224, 224))
            img = img_to_array(img)
            img = preprocess_input(img)
            img = np.expand_dims(img, axis=0)

            preds = model.predict(img, verbose=0)
            pred_class = np.argmax(preds, axis=1)[0]

            y_true.append(label)
            y_pred.append(pred_class)

        except Exception as e:
            print(f"[ERROR] {file}: {e}")

# Safety check
if len(y_true) == 0:
    print("❌ No test data found. Check your dataset/test folders.")
    exit()

# Metrics
print("\nF1 Score:", f1_score(y_true, y_pred, average='weighted'))

print("\nClassification Report:\n")
print(classification_report(y_true, y_pred, target_names=classes))