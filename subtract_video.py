import cv2
import numpy as np
import os

# capture = cv2.VideoCapture(r"C:\Users\moiza\Documents\opencv - learning\Recording 2026-04-10 191347.mp4")
# sub_m = cv2.createBackgroundSubtractorMOG2()
# # create mask for background subtraction

# while capture.isOpened():
#     r,frame = capture.read()
#     if r == True:
#         frame = cv2.resize(frame, (500,500))
#         sub_v = sub_m.apply(frame)
#         #apply mask on video to subtract
#         # background from video
#         cv2.imshow("Muneeb", frame)
#         cv2.imshow("Muneeb2", sub_v)
#         if cv2.waitKey(30) & 0xff == ord('p'):
#             break
#     else: 
#         break

# capture.release()
# cv2.destroyAllWindows()
    

capture = cv2.VideoCapture(r"C:\Users\moiza\Documents\opencv - learning\Recording 2026-04-10 191347.mp4")
c = 0
# create mask for background subtraction

while capture.isOpened():
    r,frame = capture.read()
    if r == True:
        frame = cv2.resize(frame, (500,500))
        filename = "C://Users//moiza//Documents//opencv - learning//New folder//" + str(c) + ".png"
        cv2.imwrite(filename, frame)
        cv2.imshow("Muneeb2", frame)
        c=c+1
        if cv2.waitKey(30) & 0xff == ord('p'):
            break
    else: 
        break

capture.release()
cv2.destroyAllWindows()
    