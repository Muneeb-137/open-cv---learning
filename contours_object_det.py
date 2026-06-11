import cv2
import numpy as np

def nothing(x):
    pass
# scaling uses paramter which goes through nothing

cv2.namedWindow("wscube")
cv2.createTrackbar("lb", "wscube", 0, 255, nothing)
cv2.createTrackbar("lg", "wscube", 0, 255, nothing)
cv2.createTrackbar("lr", "wscube", 0, 255, nothing)

cv2.createTrackbar("bh", "wscube", 0, 255, nothing)
cv2.createTrackbar("gh", "wscube", 0, 255, nothing)
cv2.createTrackbar("rh", "wscube", 0, 255, nothing)
# track bar for threshold

cv2.getTrackbarPos("lb", "wscube")
cv2.getTrackbarPos("lg", "wscube")
cv2.getTrackbarPos("lr", "wscube")

cv2.getTrackbarPos("bh", "wscube")
cv2.getTrackbarPos("gh", "wscube")
cv2.getTrackbarPos("rh", "wscube")

cap = cv2.VideoCapture(0)

while cap.isOpened():
    r, frame = cap.read()
    cv2.resize(frame, (500,500))
    
    if r == True:
        frame = cv2.flip(frame,1)
        cv2.imshow("Muneeb", frame)
        
        if cv2.waitKey(1) & 0xff == ord('p'):
            break
    else:
        break

cap.release()
cv2.destroyAllWindows()




