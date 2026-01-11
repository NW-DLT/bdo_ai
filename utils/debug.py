import cv2

def show(frame, title="debug"):
    cv2.imshow(title, frame)
    cv2.waitKey(1)
