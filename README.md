# Virtual Mouse Using Hand Gestures

## Project Description

This project implements a Virtual Mouse that allows users to control the computer cursor using hand gestures captured through a webcam. The system uses computer vision and hand tracking to detect finger positions and translate them into mouse actions such as cursor movement, clicking, scrolling, and dragging.

The application is built using Python along with OpenCV and MediaPipe for real-time hand detection, and PyAutoGUI for controlling the system mouse.

This project demonstrates the use of computer vision and human-computer interaction techniques to replace traditional input devices.

## Features

* Cursor movement using the index finger
* Left click using index finger and thumb pinch
* Right click using middle finger and thumb pinch
* Scroll up by moving the index finger upward
* Scroll down by moving the index finger downward
* Drag and drop functionality using pinch gesture
* Smooth cursor movement using interpolation

## Technologies Used

* Python
* OpenCV
* MediaPipe
* PyAutoGUI
* NumPy

## Requirements

Make sure Python is installed on your system. Install the required libraries using pip.

pip install opencv-python mediapipe pyautogui numpy

## How It Works

1. The webcam captures live video input.
2. MediaPipe detects the hand and tracks 21 landmarks on the hand.
3. The index finger position is mapped to screen coordinates to move the mouse cursor.
4. Distances between finger tips are calculated to detect gestures.
5. Specific gestures trigger mouse events such as clicks, scrolling, and dragging.

## Gesture Controls

Index Finger Movement
Moves the mouse cursor on the screen.

Index Finger + Thumb Pinch
Performs a left click.

Middle Finger + Thumb Pinch
Performs a right click.

Index Finger Near Top of Screen
Scrolls up.

Index Finger Near Bottom of Screen
Scrolls down.

Pinch Hold
Enables drag and drop operation.

## Running the Project

1. Clone the repository.

git clone https://github.com/yourusername/virtual-mouse.git

2. Navigate to the project directory.

cd virtual-mouse

3. Run the Python file.

python virtual_mouse.py

4. A webcam window will open and start tracking your hand gestures.

Press ESC to exit the application.

## Applications

* Touchless computer control
* Accessibility tools for users with disabilities
* Gesture based human computer interaction
* Smart environment control systems

## Future Improvements

* Add gesture based keyboard controls
* Improve gesture detection accuracy
* Support multiple hands
* Add customizable gestures
* Add GUI interface for settings

## Author

Raziya Shaik ,
Meghana Bellamkonda
