import cv2
import os
import numpy as np

dataset_path = "dataset"

faces = []
labels = []

label_dict = {}
current_label = 0

# Read all images in dataset folder
for file in os.listdir(dataset_path):
    if file.endswith(".jpg"):
        path = os.path.join(dataset_path, file)

        # Load image in grayscale
        img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)

        # ✅ FIX: Resize image to same size
        img = cv2.resize(img, (200, 200))

        faces.append(img)

        # Get name from filename
        name = file.split("_")[0]

        # Assign label
        if name not in label_dict:
            label_dict[name] = current_label
            current_label += 1

        labels.append(label_dict[name])

# Convert to numpy arrays
faces = np.array(faces)
labels = np.array(labels)

# Create recognizer
model = cv2.face.LBPHFaceRecognizer_create()

# Train model
model.train(faces, labels)

# Save trained model
model.save("face_model.yml")

print("Training complete!")
print("Label mapping:", label_dict)