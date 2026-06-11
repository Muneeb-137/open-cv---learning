import cv2
import numpy as np

cap = cv2.VideoCapture(0)

f = cv2.VideoWriter_fourcc("XVID")
#fourcc lets you know formation 
out = cv2.VideoWriter("demo.mp4", f, 40.0, (640,480))

while cap.isOpened():
    r, frame = cap.read()
    if r == True:
        frame = cv2.flip(frame,1) #flip frame on y
        out.write(frame)
        cv2.imshow("Muneeb", frame)
        if cv2.waitKey(1) & 0xff == ord("p"):
            break
    
    else:
        break
cap.release()
out.release()
cv2.destroyAllWindows()