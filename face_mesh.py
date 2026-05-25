import cv2
import mediapipe as mp


def run_face_mesh():
    mp_face_mesh = mp.solutions.face_mesh
    mp_draw = mp.solutions.drawing_utils

    cap = cv2.VideoCapture(0)

    with mp_face_mesh.FaceMesh(
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    ) as face_mesh:

        print("Clean Face Mesh Started")
        print("Press Q to quit")

        while True:
            success, frame = cap.read()

            if not success:
                print("Camera not detected")
                break

            frame = cv2.flip(frame, 1)

            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = face_mesh.process(rgb_frame)

            if results.multi_face_landmarks:
                for face_landmarks in results.multi_face_landmarks:
                    mp_draw.draw_landmarks(
                        image=frame,
                        landmark_list=face_landmarks,
                        connections=mp_face_mesh.FACEMESH_CONTOURS,
                        landmark_drawing_spec=None,
                        connection_drawing_spec=mp_draw.DrawingSpec(
                            color=(0, 255, 0),
                            thickness=1,
                            circle_radius=1
                        )
                    )

            cv2.imshow("GestureDesk AI - Clean Face Mesh", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    cap.release()
    cv2.destroyAllWindows()