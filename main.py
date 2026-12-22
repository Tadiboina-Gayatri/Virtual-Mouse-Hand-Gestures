
import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math

# Screen size
screen_width, screen_height = pyautogui.size()

# Webcam
cap = cv2.VideoCapture(0)

# MediaPipe hand detection
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# Mouse movement settings
smoothening = 5
prev_x, prev_y = 0, 0
curr_x, curr_y = 0, 0

# Click control
clicking = False

print("Virtual Mouse Started!")
print("Press Q to exit.")

while True:

    success, frame = cap.read()

    if not success:
        print("Camera not detected!")
        break

    # Mirror webcam
    frame = cv2.flip(frame, 1)

    height, width, channels = frame.shape

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(
        frame, cv2.COLOR_BGR2RGB
    )

    # Detect hands
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Index finger tip
            index = hand_landmarks.landmark[8]

            # Thumb tip
            thumb = hand_landmarks.landmark[4]

            # Convert coordinates
            x = int(index.x * width)
            y = int(index.y * height)

            # Map webcam coordinates to screen
            screen_x = np.interp(
                x, [0, width], [0, screen_width]
            )

            screen_y = np.interp(
                y, [0, height], [0, screen_height]
            )

            # Smooth mouse movement
            curr_x = prev_x + (
                screen_x - prev_x
            ) / smoothening

            curr_y = prev_y + (
                screen_y - prev_y
            ) / smoothening

            pyautogui.moveTo(
                int(curr_x), int(curr_y)
            )

            prev_x = curr_x
            prev_y = curr_y

            # Calculate distance between thumb and index
            thumb_x = int(thumb.x * width)
            thumb_y = int(thumb.y * height)

            distance = math.hypot(
                x - thumb_x,
                y - thumb_y
            )

            # Pinch gesture for left click
            if distance < 35 and not clicking:

                pyautogui.click()
                clicking = True

            elif distance > 55:

                clicking = False

            # Display index finger position
            cv2.circle(
                frame, (x, y), 10,
                (0, 255, 0), cv2.FILLED
            )

            cv2.putText(
                frame,
                "Virtual Mouse Active",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

    # Display webcam
    cv2.imshow(
        "Virtual Mouse Using Hand Gestures",
        frame
    )

    # Exit using Q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
hands.close()
cv2.destroyAllWindows()

print("Virtual Mouse Stopped!")

import cv2
import mediapipe as mp

# Initialize webcam
cap = cv2.VideoCapture(0)

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

while True:
    success, img = cap.read()

    if not success:
        print("Camera not detected")
        break

    img = cv2.flip(img, 1)

    rgb_img = cv2.cvtColor(
        img, cv2.COLOR_BGR2RGB
    )

    results = hands.process(rgb_img)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    cv2.imshow("Virtual Mouse - Hand Detection", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()
