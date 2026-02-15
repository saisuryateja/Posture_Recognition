from checks.base import PostureCheck
from ui.renderer import Renderer
import helpers
import cv2
import config.params as ConfigLoader

# render = Renderer() # Don't instantiate here, pass it in
config_loader = ConfigLoader.ConfigLoader()

class ShoulderCheck(PostureCheck):

    def __init__(self):
        self.name = "ShoulderCheck"
        self.config = config_loader.get()

    def calculate(self,frame, points, render):
        left_shoulder = points[11]
        right_shoulder = points[12]
        shoulder_angle = helpers.line_angle(left_shoulder, right_shoulder) 

        Threshold = self.config.shoulder_deviation_threshold
        horizontal_angle = self.config.horizontal_angle
        level = horizontal_angle - Threshold

        if abs(shoulder_angle) > level and abs(shoulder_angle) < horizontal_angle:
            render.draw_connection(frame, left_shoulder, right_shoulder, (0, 255, 0)) # Assuming draw_line was renamed/wrapped
            message = "Shoulder Alignment: Shoulders are aligned"
            color = (0, 255, 0) # self.green is not defined here
            print(message)  

        elif shoulder_angle < 0:
            render.draw_connection(frame, left_shoulder, right_shoulder, (0, 0, 255))
            message = "Shoulder Alignment: Left shoulder is raised"
            color = (0, 0, 255)
            print(message)
        else:
            render.draw_connection(frame, left_shoulder, right_shoulder, (0, 0, 255))
            message = "Shoulder Alignment: Right shoulder is raised"
            color = (0, 0, 255)
            print(message)
        
        # helpers.show_on_frame(f"shoulder_angle: {shoulder_angle:.1f}",self.blue)
        # helpers.show_on_frame(f"shoulder_angle: {shoulder_angle:.1f}",self.blue)
        render.show_on_frame(message, color)
        pass

    def handle_input(self, key):
        pass