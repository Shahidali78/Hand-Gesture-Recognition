import cv2
import mediapipe as mp
import numpy as np

# Initialize Mediapipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils


# Distance function for specific gestures (like OK sign)
def distance(point1, point2):
    return np.sqrt((point1.x - point2.x) ** 2 + (point1.y - point2.y) ** 2)


# Gesture detection logic
def detect_gesture(landmarks):
    finger_states = []

    # Thumb (use vertical direction for better stability in selfie/camera flips)
    thumb_up = landmarks[4].y < landmarks[3].y < landmarks[2].y
    thumb_down = landmarks[4].y > landmarks[3].y > landmarks[2].y
    finger_states.append(thumb_up)
    # Index
    finger_states.append(landmarks[8].y < landmarks[6].y)
    # Middle
    finger_states.append(landmarks[12].y < landmarks[10].y)
    # Ring
    finger_states.append(landmarks[16].y < landmarks[14].y)
    # Pinky
    finger_states.append(landmarks[20].y < landmarks[18].y)

    # Distance between thumb and index finger for OK sign
    thumb_index_dist = distance(landmarks[4], landmarks[8])

    # Gesture conditions
    other_fingers_folded = (
        not finger_states[1]
        and not finger_states[2]
        and not finger_states[3]
        and not finger_states[4]
    )

    if other_fingers_folded and thumb_up:
        return "Thumbs Up 👍"
    elif other_fingers_folded and thumb_down:
        return "Thumbs Down 👎"
    elif finger_states == [False, True, True, False, False]:
        return "Peace ✌️"
    elif finger_states == [False, False, False, False, False]:
        return "Fist ✊"
    elif finger_states == [True, True, True, True, True]:
        return "Open Hand 🖐️"
    elif finger_states == [False, True, False, False, False]:
        return "Point ☝️"
    elif finger_states == [True, True, False, False, True]:
        return "Rock Sign 🤟"
    elif finger_states == [True, False, False, False, True]:
        return "Call Me 🤙"
    elif thumb_index_dist < 0.05:
        return "OK Sign 👌"
    else:
        return "Unknown"


# Open Webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # Flip and convert to RGB
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process the frame
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            gesture = detect_gesture(hand_landmarks.landmark)

            # Display the detected gesture
            cv2.putText(frame, gesture, (10, 50), cv2.FONT_HERSHEY_SIMPLEX,
                        1.5, (0, 255, 0), 3, cv2.LINE_AA)

    cv2.imshow("Hand Gesture Recognition", frame)
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
