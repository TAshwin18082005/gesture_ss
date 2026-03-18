import cv2
import mediapipe as mp
import sys

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()

cap = cv2.VideoCapture(0)

prev_x=None

while True:

    success,img=cap.read()

    imgRGB=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

    results=hands.process(imgRGB)

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            x=handLms.landmark[9].x

            if prev_x is not None:

                if x-prev_x>0.15:

                    print("SWIPE_RIGHT")
                    sys.stdout.flush()

            prev_x=x

    cv2.imshow("Camera",img)

    if cv2.waitKey(1) & 0xFF==27:
        break

cap.release()
cv2.destroyAllWindows()