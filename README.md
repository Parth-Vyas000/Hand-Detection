# Real-Time Hand Detection with OpenCV and MediaPipe

This project implements highly accurate real-time hand detection using OpenCV and MediaPipe's advanced hand tracking system.

## Prerequisites

- Python 3.7 or higher
- Webcam (for real-time detection)
- pip (Python package installer)

## Installation

1. **Clone or download this project** to your local machine

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or install dependencies directly:
   ```bash
   pip install opencv-python opencv-contrib-python mediapipe
   ```

## How to Run

1. **Open a terminal/command prompt** in the project directory

2. **Run the main script:**
   ```bash
   python main.py
   ```

3. **Using the application:**
   - The webcam will activate and start detecting hands
   - Green rectangles and hand landmarks will be drawn around detected hands
   - Hand count will be displayed in the top-left corner
   - Press **ESC** key to exit the application

## Features

- **Highly accurate hand detection** using MediaPipe's advanced AI model
- Real-time hand tracking with 21 landmark points per hand
- Visual feedback with green bounding boxes and hand landmarks
- Hand count display
- Support for up to 2 hands simultaneously
- High confidence threshold to reduce false positives
- Simple keyboard controls (ESC to exit)

## Troubleshooting

### Common Issues:

1. **Webcam not working:**
   - Make sure your webcam is connected and not being used by another application
   - Try changing the camera index in the code: `cv2.VideoCapture(1)` instead of `cv2.VideoCapture(0)`

2. **OpenCV installation issues:**
   - On Windows, you might need to install Visual C++ redistributables
   - Try: `pip install --upgrade opencv-python`

3. **Permission errors:**
   - Make sure you have permission to access your webcam
   - On some systems, you may need to run as administrator

4. **No hands detected:**
   - Ensure good lighting conditions
   - Make sure your hands are clearly visible to the camera
   - Keep your hands within the camera frame
   - The MediaPipe model works best with clear, well-lit hand images

## File Structure

- `main.py` - Main application script with MediaPipe hand detection
- `haarcascade_hand.xml` - Legacy Haar Cascade classifier (no longer used)
- `requirements.txt` - Python dependencies including MediaPipe
- `README.md` - This file

## Customization

To use a different video source:
- Replace `cv2.VideoCapture(0)` with `cv2.VideoCapture('your_video_file.mp4')`

To adjust detection sensitivity:
- Modify the confidence thresholds in the `mp_hands.Hands()` initialization:
  - `min_detection_confidence=0.7` - Higher values = more strict detection
  - `min_tracking_confidence=0.5` - Higher values = more stable tracking
  - `max_num_hands=2` - Maximum number of hands to detect

To change visual appearance:
- Modify the bounding box color: Change `(0, 255, 0)` to any RGB color
- Adjust padding around bounding box: Change `padding = 20`

