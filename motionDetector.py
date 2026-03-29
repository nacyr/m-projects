import cv2
import datetime

# Initialize webcam
cap = cv2.VideoCapture(0)

# Initialize background
background = None
alpha = 0.5  # Background update rate

# Minimum area to consider as real movement
MIN_AREA = 2000

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    # Initialize background
    if background is None:
        background = gray.copy().astype("float")
        continue

    # Update background gradually to reduce false positives
    cv2.accumulateWeighted(gray, background, alpha)
    diff = cv2.absdiff(gray, cv2.convertScaleAbs(background))

    # Threshold the difference
    thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)[1]
    thresh = cv2.dilate(thresh, None, iterations=2)

    # Find contours
    contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    movement_detected = False

    for contour in contours:
        if cv2.contourArea(contour) < MIN_AREA:
            continue
        movement_detected = True
        (x, y, w, h) = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

    # Display status
    if movement_detected:
        cv2.putText(frame, "Movement Detected!", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    else:
        cv2.putText(frame, "No Movement", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Simple Security System", frame)

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()