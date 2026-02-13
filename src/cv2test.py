import cv2

capture = cv2.VideoCapture(0)

while True:
    ret, frame = capture.read()
    cv2.imshow("camera", frame)

    if cv2.waitKey(1) == 27: #ESC to Exit
        break

capture.release()
cv2.destroyAllWindows()