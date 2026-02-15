# Posture Recognition

Real-time posture analysis using MediaPipe and OpenCV. Detects head alignment and shoulder levelness to help maintain good posture.

## Prerequisites

- Python 3.7+
- Webcam

## Installation

1. Clone the repository or download the source code.
2. Navigate to the project directory:
   ```bash
   cd Posture_Recognition
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. Sit straight and press `C` to calibrate the head alignment check.
3. Press `ESC` to exit the application.

## Configuration

Adjust thresholds in `config/posture_config.xml`:
- `Shoulders/DeviationThreshold`: Allowed shoulder tilt angle.
- `Shoulders/HorizontalAngle`: Reference angle (usually 180).
- `Head/RatioThreshold`: Allowed head tilt ratio deviation.

## Features

- **Shoulder Alignment Check**: Detects if one shoulder is higher than the other.
- **Head Alignment Check**: Detects if head is tilted relative to shoulders.