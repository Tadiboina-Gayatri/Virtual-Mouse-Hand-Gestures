
import cv2
import time

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("Camera not detected")
else:
    print("Camera connected. Waiting for video...")

    time.sleep(2)

    while True:

        success, frame = cap.read()

        if not success or frame is None:
            print("Frame not received")
            time.sleep(1)
            continue

        frame = cv2.flip(frame, 1)

        cv2.imshow("Live Webcam", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
