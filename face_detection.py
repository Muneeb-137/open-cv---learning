import cv2

cap = cv2.VideoCapture(0)

while True:
    r,frame = cap.read()
    cv2.imshow('frame', frame)
    cv2.waitKey(1)
    #wait 1 ms before next frame
