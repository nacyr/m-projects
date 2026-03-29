import cv2
import os

# Create folder to store images
dataset_path = "dataset"
if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

# Your name
user_name = "Nasiru"   # 👉 change to your name

cap = cv2.VideoCapture(0)

count = 0

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

print("Capturing images... Look at the camera")

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1

        face = gray[y:y+h, x:x+w]

        file_name = f"{dataset_path}/{user_name}_{count}.jpg"
        cv2.imwrite(file_name, face)

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

    cv2.imshow("Capturing Face", frame)

    if cv2.waitKey(1) == 13 or count >= 50:
        break

cap.release()
cv2.destroyAllWindows()

print("Done collecting images!")