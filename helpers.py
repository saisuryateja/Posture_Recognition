import math
import cv2
import xml.etree.ElementTree as ET

_frame_logs = {}

def line_angle(p1, p2):
    dx = p2[0] - p1[0]
    dy = p1[1] - p2[1]  # invert y-axis
    return math.degrees(math.atan2(dy, dx))

def get_midpoint(points):
    center_x = int((points[11][0] + points[12][0])/2)
    center_y = int((points[11][1] + points[12][1])/2)
    center_xy = (center_x,center_y)
    return center_xy

def get_head_pitch_from_vertical(points):
    angle_from_horizontal = line_angle(points[0],get_midpoint(points))
    pitch = abs(90 - abs(angle_from_horizontal))
    return pitch