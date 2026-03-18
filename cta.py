import cv2
import winsound
import os
import requests

# ---------------------------
# File paths
# ---------------------------
video_path = "video_20250717_102539_edit.mp4"
cascade_path = os.path.join(os.path.dirname(__file__), "haarcascade_car.xml")

# ---------------------------
# Load Haar Cascade
# ---------------------------
car_cascade = cv2.CascadeClassifier(cascade_path)
if car_cascade.empty():
    raise IOError("Error loading haarcascade_car.xml. Please check the file path!")

# ---------------------------
# Constants
# ---------------------------
ALERT_ZONE_WIDTH = 150
BEEP_FREQ = 1000
BEEP_DURATION = 300

# ---------------------------
# Open video
# ---------------------------
cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    raise IOError("Error: Could not open video. Check file path or webcam!")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (800, 480))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect cars
    cars = car_cascade.detectMultiScale(gray, 1.1, 3)

    # Define alert zone
    height, width = frame.shape[:2]
    center_x = width // 2
    alert_left = center_x - ALERT_ZONE_WIDTH
    alert_right = center_x + ALERT_ZONE_WIDTH
    cv2.rectangle(frame, (alert_left, 0), (alert_right, height), (0, 0, 255), 2)

    alert_triggered = False

    for (x, y, w, h) in cars:
        car_center_x = x + w // 2

        # Draw bounding box
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        # Example feature calculation (distance, velocity, angle)
        distance = max(10, 300 - w)   # mock formula
        velocity = min(60, w // 2)    # mock formula
        angle = abs(center_x - car_center_x) // 5

        # Send request to API
        try:
            response = requests.post(
                "http://127.0.0.1:8000/predict",
                json={"distance": distance, "velocity": velocity, "angle": angle}
            )
            action = response.json().get("action", "NO_ALERT")
        except:
            action = "NO_ALERT"

        # Trigger alert
        if action == "ALERT":
            alert_triggered = True
            cv2.putText(frame, "ALERT: Vehicle in Cross Zone",
                        (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
                        1.0, (0, 0, 255), 3)

    if alert_triggered:
        winsound.Beep(BEEP_FREQ, BEEP_DURATION)

    cv2.imshow("Cross Traffic Alert", frame)

    if cv2.waitKey(10) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
