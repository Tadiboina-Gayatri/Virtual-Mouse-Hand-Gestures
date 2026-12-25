
import cv2
import mediapipe as mp
import pyautogui
import math

# Safety feature
pyautogui.FAILSAFE = True

# Webcam
cap = cv2.VideoCapture(0)

screen_width, screen_height = pyautogui.size()

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Click control
left_clicked = False
right_clicked = False

# Cursor smoothing
smooth_x = 0
smooth_y = 0
smoothening = 5

# Scroll control
previous_y = None
scroll_threshold = 0.03

while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    h, w, c = img.shape

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_img)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Finger positions
            index = hand_landmarks.landmark[8]
            thumb = hand_landmarks.landmark[4]
            middle = hand_landmarks.landmark[12]

            # Calculate cursor position
            mouse_x = int(index.x * screen_width)
            mouse_y = int(index.y * screen_height)

            # Smooth cursor movement
            smooth_x = smooth_x + (
                mouse_x - smooth_x
            ) / smoothening

            smooth_y = smooth_y + (
                mouse_y - smooth_y
            ) / smoothening

            pyautogui.moveTo(
                int(smooth_x),
                int(smooth_y)
            )

            # Scroll using index finger
            if previous_y is not None:

                movement = previous_y - index.y

                if movement > scroll_threshold:
                    pyautogui.scroll(2)

                elif movement < -scroll_threshold:
                    pyautogui.scroll(-2)

            previous_y = index.y

            # Calculate finger distances
            left_distance = math.hypot(
                thumb.x - index.x,
                thumb.y - index.y
            )

            right_distance = math.hypot(
                thumb.x - middle.x,
                thumb.y - middle.y
            )

            # Left click
            if left_distance < 0.05:

                if not left_clicked:
                    pyautogui.click(button='left')
                    left_clicked = True

            else:
                left_clicked = False

            # Right click
            if right_distance < 0.07 and left_distance > 0.08:

                if not right_clicked:
                    pyautogui.rightClick()
                    right_clicked = True

            else:
                right_clicked = False

            # Display cursor status
            cv2.putText(
                img,
                "CURSOR ACTIVE",
                (20, 110),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # Display distances
            cv2.putText(
                img,
                f"Left: {left_distance:.3f}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.putText(
                img,
                f"Right: {right_distance:.3f}",
                (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 0, 0),
                2
            )

    else:
        previous_y = None

    cv2.imshow("Virtual Mouse", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()
