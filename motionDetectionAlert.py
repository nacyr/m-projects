import cv2
import datetime
import os

# ---------------- Settings ---------------- #
MIN_AREA = 3000          # Minimum contour area to be considered real movement
ALPHA = 0.5              # Background update rate
MOTION_FRAMES = 5        # Number of consecutive frames to confirm movement
SAVE_DIR = "motion_captures"  # Directory to save screenshots
BEEP_ON_MOVEMENT = True       # Set to False if no sound is desired
# ----------------------------------------- #

if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

# Initialize webcam
cap = cv2.VideoCapture(0)

# Initialize background and counters
background = None
motion_counter = 0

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

    # Update background gradually
    cv2.accumulateWeighted(gray, background, ALPHA)
    diff = cv2.absdiff(gray, cv2.convertScaleAbs(background))

    # Threshold and dilate to highlight movement
    thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)[1]
    thresh = cv2.dilate(thresh, None, iterations=2)

    # Detect contours
    contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    movement_detected = False

    for contour in contours:
        if cv2.contourArea(contour) < MIN_AREA:
            continue
        movement_detected = True
        (x, y, w, h) = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

    # Motion persistence: only trigger if movement lasts several frames
    if movement_detected:
        motion_counter += 1
    else:
        motion_counter = 0

    if motion_counter >= MOTION_FRAMES:
        cv2.putText(frame, "Movement Detected!", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        # Optional beep and save screenshot once per motion
        if BEEP_ON_MOVEMENT:
            try:
                import winsound
                winsound.Beep(1000, 200)
            except:
                pass  # Works only on Windows

        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        cv2.imwrite(f"{SAVE_DIR}/motion_{timestamp}.jpg", frame)

        # Reset counter to avoid multiple alerts for same motion
        motion_counter = 0
    else:
        cv2.putText(frame, "No Movement", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Display video
    cv2.imshow("Smart Security System", frame)

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()