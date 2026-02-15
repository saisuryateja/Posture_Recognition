from checks.base import PostureCheck
import helpers
import time

class HeadCheck(PostureCheck):
    def __init__(self, config):
        super().__init__()
        self.name = "HeadCheck"
        self.config = config

        self.baseline_ratio = None
        self._baseline_samples = []
        self._baseline_start_time = None
        self.BASELINE_DURATION = 3.0  # seconds

        self.green = (0, 255, 0)
        self.red = (0, 0, 255)
        self.blue = (255, 0, 0)

    # ---------------- CALIBRATION ---------------- #

    def start_baseline_calibration(self):
        self._baseline_samples.clear()
        self._baseline_start_time = time.time()
        self.baseline_ratio = None

    def collect_baseline_sample(self, points):
        shoulder_width = abs(points[12][0] - points[11][0])
        if shoulder_width == 0:
            return False

        vertical_diff = abs(points[0][1] - helpers.get_midpoint(points)[1])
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

    # ---------------- MAIN LOGIC ---------------- #

    def calculate(self, frame, landmarks, render, key):
        nose = landmarks[0]
        left_shoulder = landmarks[11]
        right_shoulder = landmarks[12]

        shoulder_width = abs(right_shoulder[0] - left_shoulder[0])
        if shoulder_width == 0:
            return

        vertical_diff = abs(nose[1] - helpers.get_midpoint(landmarks)[1])
        current_ratio = vertical_diff / shoulder_width

        # ---- Start calibration (key press ONCE) ---- #
        if key == ord('c') and self._baseline_start_time is None:
            self.start_baseline_calibration()

        # ---- Calibration in progress ---- #
        if self._baseline_start_time is not None and self.baseline_ratio is None:
            done = self.collect_baseline_sample(landmarks)

            elapsed = time.time() - self._baseline_start_time
            remaining = max(0, self.BASELINE_DURATION - elapsed)

            render.show_on_frame(
                f"Calibrating... Sit straight ({remaining:.1f}s)",
                color=(0, 255, 255)
            )

            if done:
                baseline = self.finalize_baseline()
                render.show_on_frame(
                    f"Baseline set: {baseline:.3f}",
                    color=self.green
                )
            return

        # ---- Require calibration ---- #
        if self.baseline_ratio is None:
            render.show_on_frame("Head Alignment: Not calibrated. Press C to calibrate", color=self.blue)
            return

        # ---- Posture evaluation ---- #
        ratio_deviation = current_ratio - self.baseline_ratio
        threshold = self.config.head_ratio_threshold

        if abs(ratio_deviation) <= threshold:
            message = "Head Alignment: Head is neutral"
            color = self.green
        elif ratio_deviation < 0:
            message = "Head Alignment: Lift head up"
            color = self.red
        else:
            message = "Head Alignment: Lower your head"
            color = self.red

        render.show_on_frame(message, color)

    def handle_input(self, key):
        pass