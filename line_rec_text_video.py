import numpy as np
import cv2

cap = cv2.VideoCapture(0) #make use of camera

while True:
    r, frame = cap.read()
    width = int(cap.get(3))
    height = int(cap.get(4))
    
    image = cv2.line(img = frame,
    pt1 = (0,height),
    pt2 = (width,0),
    color = (255,0,0),
    thickness = 3,
    lineType = cv2.LINE_8)
    
    image2 = cv2.line(img = image,
    pt1 = (0,0),
    pt2 = (width,height),
    color = (255,0,0),
    thickness = 3, 
    lineType = cv2.LINE_8)
    
    image3 = cv2.rectangle(img = image2,
    pt1 = (180,30),
    pt2 = (480,80),
    color = (255,0,0),
    thickness=-1)
    
    image4 = cv2.putText(img = image3,
    text= "How are you?",
    org = (185,65),
    fontFace = cv2.FONT_HERSHEY_DUPLEX,
    fontScale = 1.3,
    color = (0,255,255),
    thickness = 3,
    lineType = cv2.LINE_8,
    bottomLeftOrigin = False)
    
    image5 = cv2.putText(img = image4,
    text= "How are you?",
    org = (185,75),
    fontFace = cv2.FONT_HERSHEY_DUPLEX,
    fontScale = 1.3,
    color = (0,255,255),
    thickness = 3,
    lineType = cv2.LINE_8,
    bottomLeftOrigin = True)
    
    cv2.imshow("frame", image4)
    if cv2.waitKey(1) & 0xff == ord('p'):
        break

cap.release() #release camera/resource
cv2.destroyAllWindows()