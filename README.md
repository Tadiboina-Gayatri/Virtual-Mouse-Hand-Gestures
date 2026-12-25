# Virtual Mouse Using Hand Gestures

## Project Overview
Virtual Mouse Using Hand Gestures is a Python-based desktop application that allows users to control the computer mouse using hand movements detected through a webcam.

## Features
- Real-time hand detection using a webcam.
- Move the mouse cursor using the index finger.
- Left-click using a hand gesture.
- Right-click using a hand gesture.
- Desktop control panel.
- Start and Stop controls.
- Desktop shortcut to open the control panel.

## Technologies Used
- Python
- OpenCV
- MediaPipe
- PyAutoGUI
- Tkinter

## Project Structure
```text
Virtual-Mouse-Hand-Gestures/
│
├── main.py
├── virtual_mouse.py
├── control_panel.py
├── camera_test.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Create and activate a virtual environment.
5. Install the required packages:

```bash
pip install -r requirements.txt
```

## How to Run

Run the control panel:

```bash
python control_panel.py
```

Click **Start** to launch the virtual mouse.

Click **Stop** to stop the application.

## Mouse Controls
- Move your index finger to move the cursor.
- Use the configured pinch gesture for left-click.
- Use the configured pinch gesture for right-click.

## Requirements
- Python 3.11
- Working webcam
- Windows desktop
- Required Python libraries listed in `requirements.txt`

## Author
Tadiboina Gayatri

## Project Screenshot

![Virtual Mouse Control Panel](./screenshots/control-panel.png)