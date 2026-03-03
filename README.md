# Hand Gesture Recognition (MediaPipe + OpenCV)

Real-time hand gesture recognition using a webcam, MediaPipe hand landmarks, and OpenCV rendering.

This project detects common hand signs and overlays the predicted label directly on the video stream.

## Features

- Real-time hand landmark detection
- Lightweight inference (CPU-friendly)
- Gesture classification from landmark rules
- On-screen gesture label visualization

## Supported Gestures

The current implementation recognizes:

1. Peace
2. Fist
3. Open Hand
4. Point
5. Thumbs Up
6. Thumbs Down
7. Rock Sign
8. Call Me
9. OK Sign

If no rule matches, it shows `Unknown`.

## Project Structure

```text
hand_gesture_recognition/
|- hand_gesture.py
|- requirements.txt
|- README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/hand-gesture-recognition.git
cd hand-gesture-recognition
```

### 2. Create and activate a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run:

```bash
python hand_gesture.py
```

Controls:

- Press `q` to quit the webcam window.

## How It Works

1. Captures frames from webcam (`cv2.VideoCapture(0)`).
2. Detects one hand with MediaPipe Hands.
3. Extracts landmark positions (21 hand keypoints).
4. Applies rule-based checks on finger states and distances.
5. Displays the detected gesture in real time.

## Requirements

- Python 3.10+ (tested on Python 3.12)
- Webcam

Dependencies are pinned in [`requirements.txt`](./requirements.txt).

## Troubleshooting

- `No module named cv2`: install dependencies inside your active virtual environment.
- MediaPipe attribute/API errors: ensure you are using the pinned version from `requirements.txt`.
- Webcam not opening: check camera permissions and close other apps using the camera.

## Demo

Add your demo GIF/video here after recording:

```md
![Demo](assets/demo.gif)
```

or

```md
[Watch Demo Video](https://your-demo-link)
```

## Future Improvements

- Add more gestures
- Improve robustness for left/right hand and rotation
- Add confidence score display
- Train an ML classifier on landmark features

## License

Choose a license (for example MIT) and add a `LICENSE` file.
