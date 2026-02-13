import math
import cv2
import xml.etree.ElementTree as ET

_frame_logs = {}

def line_angle(p1, p2):
    dx = p2[0] - p1[0]
    dy = p1[1] - p2[1]  # invert y-axis
    return math.degrees(math.atan2(dy, dx))

def get_line_center(p1,p2):
    center_x = int((p1[0] + p2[0])/2)
    center_y = int((p1[1] + p2[1])/2)
    center_xy = (center_x,center_y)
    return center_xy

def get_head_pitch_from_vertical(p1, p2):
    angle_from_horizontal = line_angle(p1,p2)
    pitch = abs(90 - abs(angle_from_horizontal))
    return pitch

# def show_on_frame(frame, shoulder_angle):
#     cv2.putText(
#     frame,
#     f"Shoulder angle: {shoulder_angle:.1f}",
#     (30, 90),
#     cv2.FONT_HERSHEY_SIMPLEX,
#     0.7,
#     (255, 255, 255),
#     2
# )

def show_on_frame(text, color=(255,255,255)):
    _frame_logs[str(text)] = color

def render_frame_logs(frame, start_x=30, start_y=40, line_gap=30,
                      color=(255,255,255), scale=0.7):
    y = start_y
    for text, color in _frame_logs.items():
        cv2.putText(
            frame,
            text,
            (start_x, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            scale,
            color,
            2
        )
        y += line_gap

def clear_frame_logs():
    _frame_logs.clear()
    
def load_config(path="posture_config.xml"):
    tree = ET.parse(path)
    root = tree.getroot()

    config = {
        "shoulder_threshold": float(
            root.find("Shoulders/DeviationThreshold").text
        ),
        "horizontal_angle": float(
            root.find("Shoulders/HorizontalAngle").text
        ),
        "ratio_threshold": float(
            root.find("Head/RatioThreshold").text
        )
    }
    return config

def get_shoulder_deviation_threshold():
    config = load_config("posture_config.xml")
    return config["shoulder_threshold"]

def get_horizontal_angle():
    config = load_config("posture_config.xml")
    return config["horizontal_angle"]

def get_ratio_threshold():
    config = load_config("posture_config.xml")
    return config["ratio_threshold"]