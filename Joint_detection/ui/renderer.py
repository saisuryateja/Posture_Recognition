import cv2

class Renderer:
    def __init__(self):
        self._frame_logs = {}
        self.white = (255,255,255)
        self.green = (0,255,0)
        self.red = (0,0,255)
        self.blue = (255,0,0)
        self.yellow = (0,255,255)

    def show_on_frame(self, text, color=None):
        if color is None:
            color = self.white
        self._frame_logs[str(text)] = color

    def render_frame_logs(self, frame, start_x=30, start_y=40, line_gap=30,
                        color=None, scale=0.7):
        if color is None:
            color = self.white
        y = start_y
        for text, log_color in self._frame_logs.items():
            cv2.putText(
                frame,
                text,
                (start_x, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                scale,
                log_color,
                2
            )
            y += line_gap

    def clear_frame_logs(self):
        self._frame_logs.clear() 

    def draw_connection(self, frame, p1, p2, color=None):
        if color is None:
            color = self.white
        cv2.line(frame, p1, p2, color, 2)