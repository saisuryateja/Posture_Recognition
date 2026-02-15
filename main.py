import cv2
import mediapipe as mp
import helpers
import time
import ui.renderer as renderer
from checks.shoulder import ShoulderCheck
from checks.head import HeadCheck
from config.params import ConfigLoader

print(mp.__version__)

config_loader = ConfigLoader()
config = config_loader.load()

shoulder_check = ShoulderCheck() # Should handle its own config or accept it? Logic says inner load.
head_check = HeadCheck(config) # Requires config now

# Initialize MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

# For drawing landmarks
mp_draw = mp.solutions.drawing_utils

# Open camera
cap = cv2.VideoCapture(0)

important_points = [0, 11, 12] #all the necessary points

# later_points = [ 7, 8, 9, 10,]

points = {} #dictionary to store points

# Pr = posture_recognition.PostureRecognition()
render = renderer.Renderer()

print("System Ready. Press 'C' to Calibrate (Head), 'ESC' to Exit.")

last_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(rgb)

    if results.pose_landmarks:
        landmarks = results.pose_landmarks.landmark

        for idx in important_points:
            lm = landmarks[idx]

            # Convert normalized coords to pixels
            x = int(lm.x * w)
            y = int(lm.y * h)

            #collecting points
            points[idx] = (x,y)

            # Draw point
            cv2.circle(frame, (x, y), 8, (255, 0, 0), -1)
        
        #finding the center between shoulders
        shoulder_center = helpers.get_midpoint(points)

        cv2.circle(frame, (shoulder_center[0], shoulder_center[1]), 8, (0, 255, 0), -1)

        key = cv2.waitKey(1) & 0xFF

        # get_line_tilt(frame,left_shoulder,right_shoulder)

        '''calculating the angle instead of tilt as user can move forward/backward which can break'''

        # Pr.get_shoulder_status(frame, points, render)
        shoulder_check.calculate(frame,points, render)
        head_check.calculate(frame, points, render, key)

        #nose to left_shoulder
        render.draw_connection(frame, points[0],points[11])
        
        #nose to right_shoulder
        render.draw_connection(frame, points[0],points[12])

        #nose to center of shoulders
        render.draw_connection(frame, points[0],shoulder_center)

        render.render_frame_logs(frame)
        render.clear_frame_logs()

        curr_time = time.time()
        fps = 1 / (curr_time - last_time) if curr_time > last_time else 0
        last_time = curr_time
        cv2.putText(frame, f"FPS: {int(fps)}", (w - 100, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)


    cv2.imshow("Selected Landmarks Only", frame)

    #press escape to exit
    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()