import cv2
import mediapipe as mp
import helpers
import posture_recognition
import time

print(mp.__version__)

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

Pr = posture_recognition.PostureRecognition()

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
        
        nose = points[0]
        left_shoulder = points[11]
        right_shoulder = points[12]
        
        #finding the center between shoulders
        shoulder_center = helpers.get_line_center(left_shoulder,right_shoulder)

        cv2.circle(frame, (shoulder_center[0], shoulder_center[1]), 8, (0, 255, 0), -1)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('c'):
            Pr.start_baseline_calibration()

        if Pr.baseline_ratio is None and Pr._baseline_start_time is not None:
            done = Pr.collect_baseline_sample(
                left_shoulder, right_shoulder, nose, shoulder_center
            )

            helpers.show_on_frame("Calibrating... Sit straight")

            if done:
                baseline = Pr.finalize_baseline()
                helpers.show_on_frame(f"Baseline set: {baseline:.3f}")

        # get_line_tilt(frame,left_shoulder,right_shoulder)

        '''calculating the angle instead of tilt as user can move forward/backward which can break'''

        Pr.get_shoulder_status(frame,left_shoulder,right_shoulder)
        Pr.head_pitch_status(frame,left_shoulder,right_shoulder,shoulder_center,nose)

        #nose to left_shoulder
        cv2.line(frame, nose, left_shoulder, (255, 0, 0), 2)

        #nose to right_shoulder
        cv2.line(frame, nose, right_shoulder, (255, 0, 0), 2)

        #nose to center of shoulders
        cv2.line(frame, nose, shoulder_center, (255, 0, 0), 2)

        helpers.render_frame_logs(frame)
        helpers.clear_frame_logs()

    cv2.imshow("Selected Landmarks Only", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()