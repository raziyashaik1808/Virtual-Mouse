import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math
import time
import os

# Suppress TensorFlow/MediaPipe logs
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

# Initialize MediaPipe and drawing utils
mpHands = mp.solutions.hands
hands = mpHands.Hands(max_num_hands=1)
mpDraw = mp.solutions.drawing_utils

# Get screen resolution
screenW, screenH = pyautogui.size()

# Set up webcam
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

# Create OpenCV window
cv2.namedWindow("Virtual Mouse", cv2.WINDOW_NORMAL)

# Variables
prev_x, prev_y = 0, 0
dragging = False
click_delay = 0.3
last_click_time = 0

def find_distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

def smooth_move(prev, curr, factor=5):
    return prev + (curr - prev) // factor

while True:
    success, img = cap.read()
    if not success:
        print("Camera not working.")
        break

    img = cv2.flip(img, 1)
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(imgRGB)

    if result.multi_hand_landmarks:
        handLms = result.multi_hand_landmarks[0]
        lmList = []

        for id, lm in enumerate(handLms.landmark):
            cx, cy = int(lm.x * 640), int(lm.y * 480)
            lmList.append((cx, cy))

        mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

        index_finger = lmList[8]
        thumb_tip = lmList[4]
        middle_finger = lmList[12]

        # Move mouse
        x, y = index_finger
        screenX = np.interp(x, (100, 540), (0, screenW))
        screenY = np.interp(y, (100, 380), (0, screenH))
        cur_x = smooth_move(prev_x, screenX)
        cur_y = smooth_move(prev_y, screenY)
        pyautogui.moveTo(cur_x, cur_y)
        prev_x, prev_y = cur_x, cur_y

        # Distances for gestures
        pinch_index = find_distance(index_finger, thumb_tip)
        pinch_middle = find_distance(middle_finger, thumb_tip)

        now = time.time()

        # Left click
        if pinch_index < 40 and now - last_click_time > click_delay:
            pyautogui.click()
            last_click_time = now
            cv2.putText(img, "Left Click", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # Right click
        elif pinch_middle < 40 and now - last_click_time > click_delay:
            pyautogui.rightClick()
            last_click_time = now
            cv2.putText(img, "Right Click", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        # Scroll
        elif index_finger[1] < 150:
            pyautogui.scroll(10)
            cv2.putText(img, "Scroll Up", (10, 130), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        elif index_finger[1] > 350:
            pyautogui.scroll(-10)
            cv2.putText(img, "Scroll Down", (10, 130), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        # Dragging
        if pinch_index < 40:
            if not dragging:
                pyautogui.mouseDown()
                dragging = True
                cv2.putText(img, "Dragging", (10, 170), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
        else:
            if dragging:
                pyautogui.mouseUp()
                dragging = False

    cv2.imshow("Virtual Mouse", img)
    if cv2.waitKey(1) == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
