import cv2
import numpy as np

img = cv2.imread("images/brad_pitt.jpg")
img = cv2.resize(img, (400,400))
#print(img)
# to crop use img[y1:y2 ,   x1:x2]
#y1 crops from top to bottom 
#y2 crops from bottom to top
#x1 crops from left ro right
#x2 crops from right to left

# 0 -------------->400 x direction
# 0 to 400 from top to bottom a little different
#than normal y axis

crop = img[150:190 , 130:230]

cv2.imshow("Muneeb1", img)
cv2.imshow("Muneeb2", crop)
cv2.waitKey(0)
cv2.destroyAllWindows()