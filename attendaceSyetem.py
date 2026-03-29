import cv2
import pandas as pd
from datetime import datetime
import os

# -------------------------------
# Load trained model
# -------------------------------
model = cv2.face.LBPHFaceRecognizer_create()
model.read("face_model.yml")

# Label dictionary (matches training)
label_dict = {0: "Nasiru"}  # Add more if you trained more people

# Face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# -------------------------------
# Webcam
# -------------------------------
cap = cv2.VideoCapture(0)

# -------------------------------
# Attendance CSV
# -------------------------------
attendance_file = "attendance.csv"
if not os.path.exists(attendance_file):
    df = pd.DataFrame(columns=["Name", "Time"])
    df.to_csv(attendance_file, index=False)

# Load existing attendance
attendance_df = pd.read_csv(attendance_file)
logged_names = set(attendance_df["Name"].tolist())

print("Press 'q' to quit")

# -------------------------------
# Recognition Settings
# -------------------------------
THRESHOLD = 60  # lower = stricter, adjust for best accuracy

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    access_message = "No face detected"

    for (x, y, w, h) in faces:
        # Crop and preprocess face
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (200, 200))
        face = cv2.equalizeHist(face)  # improve lighting robustness

        # Predict
        label, confidence = model.predict(face)

        # Stricter threshold check
        if confidence < THRESHOLD:
            name = label_dict[label]
            color = (0, 255, 0)
            access_message = f"Access Granted: {name}"

            # Log attendance only once per session
            if name not in logged_names:
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                df = pd.DataFrame([[name, now]], columns=["Name", "Time"])
                df.to_csv(attendance_file, mode='a', header=False, index=False)
                logged_names.add(name)
                print(f"{name} logged at {now}")
        else:
            name = "Unknown"
            color = (0, 0, 255)
            access_message = "Access Denied"

        # Draw rectangle and label
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(frame, access_message, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

    # Show webcam feed
    cv2.imshow("Face Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()