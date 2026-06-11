import cv2
import numpy as np
import os

img = cv2.imread("images/black-and-white-chess-board.jpg")
img = cv2.resize(img, (0,0), fx = 0.75, fy = 0.75)

#algorithms work easier on grayscale images 
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

corners = cv2.goodFeaturesToTrack(image = gray,
    maxCorners = 300, # number of best corners
    qualityLevel = 0.001,#minimum quality of corners 0-1
    minDistance = 5.0) #min ecludiean distance
    #min distance between two corners
    #sqrt((x2-x1)^2 + (y2-y1)^2)
corners = corners.astype(int) # turn float into integers

for corner in corners:
    x,y = corner.ravel()
    cv2.circle(img, (x,y), 3, (255,0,0), -1)


for i in range(len(corners) - 1):
    corner1 = tuple(corners[i][0])
    corner2 = tuple(corners[i + 1][0])
    color = tuple(np.random.randint(0, 255, size=3).tolist())
    cv2.line(img, corner1, corner2, color, 1)

cv2.imshow("chessboard", img)
cv2.waitKey(0)
cv2.destroyAllWindows()