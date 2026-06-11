import cv2
import numpy as np
import os

capture = cv2.VideoCapture(r"C:\Users\moiza\Documents\opencv - learning\Recording 2026-04-10 191347.mp4")


# #checks if video is open or not
# #reads 1 frame from video/camera
# # if r == true frame was successfully read
#if video is continuosuly running you get r = True
#r is boolean data that has all frames
# #frame is actual image/frame from video
# #cv2.imshow displays current frame in window Muneeb
# #waits 30 ms before showing next frame 
# #smaller wait  = faster
# #gets last 8 bits of key code and if p pressed stop

while capture.isOpened():
    r, frame = capture.read() #reads 1 frame from video
    if r == True:
        frame = cv2.resize(frame, (500,500))
        cv2.imshow("Muneeb", frame)
        if cv2.waitKey(5) & 0xff == ord('p'):
            break
    else: 
        break

# capture.release() #closes/frees video or webcam source
# cv2.destroyAllWindows()

# capture = cv2.VideoCapture(0)

# while True:
#     r,frame = capture.read()
#     if r == True:
#         frame = cv2.resize(frame, (400,400))
#         cv2.imshow("Muneeb", frame)
#         if cv2.waitKey(30) & 0xff == ord('p'):
#             break
#     else:
#         break

# capture.release()
# cv2.destroyAllWindows()
    
    
