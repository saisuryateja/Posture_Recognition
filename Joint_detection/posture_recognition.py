import helpers
import cv2
import time

class PostureRecognition:
    
    def __init__(self):
        self.baseline_ratio = None
        self._baseline_samples = []
        self._baseline_start_time = None
        self.BASELINE_DURATION = 3.0  # second
        self.blue = (255,0,0)
        self.green = (0,255,0)
        self.red = (0,0,255)
        pass

    def start_baseline_calibration(self):
        self._baseline_samples = []
        self._baseline_start_time = time.time()
        self.baseline_ratio = None
    
    def collect_baseline_sample(self, left_shoulder, right_shoulder, nose, shoulder_center):
        if self._baseline_start_time is None:
            return False  # calibration not started

        shoulder_width = abs(right_shoulder[0] - left_shoulder[0])
        if shoulder_width == 0:
            return False

        vertical_diff = abs(shoulder_center[1] - nose[1])
        ratio = vertical_diff / shoulder_width

        self._baseline_samples.append(ratio)

        elapsed = time.time() - self._baseline_start_time
        return elapsed >= self.BASELINE_DURATION
    
    def finalize_baseline(self):
        if not self._baseline_samples:
            return None

        self.baseline_ratio = sum(self._baseline_samples) / len(self._baseline_samples)
        self._baseline_start_time = None
        self._baseline_samples.clear()
        return self.baseline_ratio

    def get_shoulder_status(self,frame,left_shoulder,right_shoulder):
        shoulder_angle = helpers.line_angle(left_shoulder, right_shoulder) 
        Threshold = helpers.get_shoulder_deviation_threshold()
        horizontal_angle = helpers.get_horizontal_angle()
        level = horizontal_angle - Threshold

        if(abs(shoulder_angle) > level and abs(shoulder_angle) < horizontal_angle):
            cv2.line(frame, left_shoulder, right_shoulder, (0, 255, 0), 2)
            message = "shoulders are aligned"
            color = self.green
            print(message)

        elif(shoulder_angle < 0):
            cv2.line(frame, left_shoulder, right_shoulder, (0, 0, 255), 2)
            message = "left shoulder is raised"
            color = self.red
            print(message)
        else:
            cv2.line(frame, left_shoulder, right_shoulder, (0, 0, 255), 2)
            message = "right shoulder is raised"
            color = self.red
            print(message)
        
        # helpers.show_on_frame(f"shoulder_angle: {shoulder_angle:.1f}",self.blue)
        helpers.show_on_frame(message,color)

    def head_pitch_status(self,frame,left_shoulder,right_shoulder,shoulder_center,nose):

        # pitch = helpers.get_head_pitch_from_vertical(center_xy, nose)
        # angle = helpers.line_angle(center_xy, nose)

        shoulder_width = abs(right_shoulder[0] - left_shoulder[0])
        vertical_diff = abs(shoulder_center[1] - nose[1])
        current_ratio  = vertical_diff / shoulder_width

        if self.baseline_ratio is None:
            helpers.show_on_frame("Press C to calibrate")
            return
        
        ratio_deviation = current_ratio - self.baseline_ratio
        
        ratio_threshold = helpers.get_ratio_threshold()

        if abs(ratio_deviation) <= ratio_threshold:
            message = "Head is neutral"
            color = self.green
            print(message)
        elif ratio_deviation < 0:
            message = "Lift head up"
            color = self.red
            print(message)
        else:
            message = "Lower your head"
            color = self.red
            print(message)

        helpers.show_on_frame(message,color)

        # helpers.show_on_frame(f"head_pitch: {current_ratio:.1f}",color = self.blue)
        # helpers.show_on_frame(f"baseline_ratio:{self.baseline_ratio:.1f}",color = self.blue)
        # helpers.show_on_frame(f"ratio_deviation:{ratio_deviation:.1f}",color = self.blue)
    
    def get_line_tilt(self,frame,p1,p2):
        if abs(p1[1] - p2[1]) < 10:
            #drawing lines after collecting all the points
            cv2.line(frame, p1, p2, (0, 255, 0), 2)
        else:
            cv2.line(frame, p1, p2, (0, 0, 255), 2)