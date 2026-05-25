import cv2
import mediapipe as mp
import pyautogui
import time


keys = [
    list("QWERTYUIOP"),
    list("ASDFGHJKL"),
    list("ZXCVBNM")
]


def draw_keyboard(frame):

    positions = []

    start_y = 180
    key_w = 80
    key_h = 80

    for row_i, row in enumerate(keys):

        start_x = 40 + row_i * 40

        for col_i, key in enumerate(row):

            x = start_x + col_i * 90
            y = start_y + row_i * 90

            cv2.rectangle(
                frame,
                (x, y),
                (x + key_w, y + key_h),
                (255, 255, 255),
                2
            )

            cv2.putText(
                frame,
                key,
                (x + 25, y + 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 255, 255),
                2
            )

            positions.append(
                (key, x, y, x + key_w, y + key_h)
            )

    return positions


def run_virtual_mouse():

    cam = cv2.VideoCapture(0)

    hands = mp.solutions.hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7
    )

    draw = mp.solutions.drawing_utils

    current_key = None
    start_time = 0
    delay = 1

    print("Auto Virtual Keyboard Started")
    print("Point finger → Auto type")
    print("Press Q → Exit")

    while True:

        ok, frame = cam.read()

        if not ok:
            break

        frame = cv2.flip(frame, 1)

        keyboard = draw_keyboard(frame)

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        result = hands.process(rgb)

        if result.multi_hand_landmarks:

            for hand in result.multi_hand_landmarks:

                draw.draw_landmarks(
                    frame,
                    hand,
                    mp.solutions.hands.HAND_CONNECTIONS
                )

                finger = hand.landmark[8]

                h, w, _ = frame.shape

                x = int(finger.x * w)
                y = int(finger.y * h)

                cv2.circle(
                    frame,
                    (x, y),
                    12,
                    (0, 255, 0),
                    -1
                )

                detected = None

                for key, x1, y1, x2, y2 in keyboard:

                    if x1 < x < x2 and y1 < y < y2:

                        detected = key

                        cv2.rectangle(
                            frame,
                            (x1, y1),
                            (x2, y2),
                            (0, 255, 0),
                            -1
                        )

                        cv2.putText(
                            frame,
                            key,
                            (x1 + 25, y1 + 50),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (0, 0, 0),
                            2
                        )

                        break

                if detected:

                    if current_key != detected:

                        current_key = detected
                        start_time = time.time()

                    elif time.time() - start_time > delay:

                        pyautogui.write(
                            detected.lower()
                        )

                        print(
                            "Typed:",
                            detected
                        )

                        start_time = time.time()

                else:

                    current_key = None

        cv2.imshow(
            "GestureDesk AI Auto Keyboard",
            frame
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cam.release()

    cv2.destroyAllWindows()