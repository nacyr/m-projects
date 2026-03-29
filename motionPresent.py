import cv2  # OpenCV library for computer vision
import datetime  # For timestamps
import os  # For file/directory operations
import random  # For rotating colors for multiple motions

# ---------------- Settings ---------------- #
MIN_AREA = 2000          # Minimum area (in pixels) to consider as real motion
ALPHA = 0.5              # Rate at which the background updates to adapt to lighting changes
MOTION_FRAMES = 5        # Number of consecutive frames that must detect motion to confirm it
SAVE_DIR = "motion_captures"  # Folder where motion screenshots will be saved
BEEP_ON_MOVEMENT = True  # Whether to play a beep sound on motion detection
# ----------------------------------------- #

# Create folder to save screenshots if it doesn't exist
if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

# Initialize the webcam
cap = cv2.VideoCapture(0)

# Initialize background frame and motion counter
background = None
motion_counter = 0

# Define colors for rectangles around multiple moving objects
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0)]

# Start processing frames in a loop
while True:
    ret, frame = cap.read()  # Read a frame from the webcam
    if not ret:
        break  # If frame not captured correctly, exit loop

    # Convert the frame to grayscale for simpler processing
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Apply Gaussian blur to reduce noise and small lighting variations
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    # Initialize background if it's the first frame
    if background is None:
        background = gray.copy().astype("float")  # Convert to float for averaging
        continue  # Skip processing for first frame

    # Gradually update background to adapt to slow lighting changes
    cv2.accumulateWeighted(gray, background, ALPHA)
    # Compute absolute difference between current frame and background
    diff = cv2.absdiff(gray, cv2.convertScaleAbs(background))
    # Apply threshold to highlight significant differences (motion)
    thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)[1]
    # Dilate thresholded image to fill in holes
    thresh = cv2.dilate(thresh, None, iterations=2)

    # Find contours (shapes) in the thresholded image
    contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    movement_detected = False  # Flag to track if motion is detected in this frame

    # Loop through all contours found
    for i, contour in enumerate(contours):
        if cv2.contourArea(contour) < MIN_AREA:
            continue  # Ignore small contours (noise)
        movement_detected = True  # Motion detected
        # Get bounding rectangle around moving object
        (x, y, w, h) = cv2.boundingRect(contour)
        color = colors[i % len(colors)]  # Choose a color for the rectangle
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)  # Draw rectangle

    # Motion persistence: only confirm if motion lasts multiple frames
    if movement_detected:
        motion_counter += 1
    else:
        motion_counter = 0  # Reset counter if no motion

    # If motion confirmed across several frames
    if motion_counter >= MOTION_FRAMES:
        # Display "Movement Detected!" on frame
        cv2.putText(frame, "Movement Detected!", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        # Play beep sound based on total motion size
        if BEEP_ON_MOVEMENT:
            try:
                import winsound  # Windows-only sound module
                total_area = sum([cv2.contourArea(c) for c in contours])  # Sum of all moving areas
                if total_area < 5000:
                    winsound.Beep(800, 150)  # Small motion beep
                else:
                    winsound.Beep(1200, 300) # Large motion beep
            except:
                pass  # If winsound not available, ignore

        # Save screenshot of motion
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")  # Unique filename
        cv2.imwrite(f"{SAVE_DIR}/motion_{timestamp}.jpg", frame)

        motion_counter = 0  # Reset counter to avoid multiple alerts for same motion
    else:
        # Display "No Movement" if motion not persistent
        cv2.putText(frame, "No Movement", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Display live timestamp on bottom-left corner
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cv2.putText(frame, ts, (10, frame.shape[0] - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

    # Show the frame in a window
    cv2.imshow("Super Smart Security System", frame)

    # Quit the program if 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release webcam and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()