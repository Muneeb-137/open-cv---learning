import cv2 
import numpy as np
import os

img = cv2.imread("images/morgan freeman.jpg", -1)
# -1 read image unchanged, including alpha channel 
# 0 is grayscale image/black and white image
# 1 read image as color, ignore alpha channel
print(img)
print(img.shape)
img = cv2.resize(img, (450,450))

#put text on image
txt = cv2.putText(img = img,
text = "what's good",
org = (125,30),
fontFace = cv2.FONT_HERSHEY_DUPLEX, #font type
fontScale = 1, # font size
color = (255,0,0),
thickness = 2,
lineType = cv2.LINE_AA,
bottomLeftOrigin = False) #optional, when true 
#origin is bottom left corner otherwise top-left

#reverse text on image
txt = cv2.putText(img = txt,
text = "what's good",
org = (125,40),
fontFace = cv2.FONT_HERSHEY_DUPLEX, #font type
fontScale = 1, # font size
color = (255,0,0),
thickness = 2,
lineType = cv2.LINE_AA,
bottomLeftOrigin = True) #optional, when true 
#origin is bottom left corner otherwise top-left


cv2.imshow("Muneeb", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
