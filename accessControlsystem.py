import cv2

# Load trained model
model = cv2.face.LBPHFaceRecognizer_create()
model.read("face_model.yml")

# Label dictionary (make sure it matches training)
label_dict = {0: "Nasiru"}  # Add more if needed

# Load face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Start webcam
cap = cv2.VideoCapture(0)

print("Press 'q' to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    access_message = "No face detected"

    for (x, y, w, h) in faces:
        face = gray[y:y+h, x:x+w]

        # Predict
        label, confidence = model.predict(face)

        if confidence < 100:
            name = label_dict[label]
            color = (0, 255, 0)
            access_message = f"Access Granted: {name}"
        else:
            name = "Unknown"
            color = (0, 0, 255)
            access_message = "Access Denied"

        # Draw rectangle and label
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(frame, access_message, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

    # Show live feed
    cv2.imshow("Face Access Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()