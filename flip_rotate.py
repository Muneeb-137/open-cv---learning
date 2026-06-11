import cv2
import numpy as np

img = cv2.imread("images/morgan freeman")
img = cv2.resize(img, (400,400))

img1 = cv2.flip(img,1) # y-axis
img2 = cv2.flip(img, 0) # x-axis
img3 = cv2.flip(img, -1) # z-axis

img4 = cv2.rotate(img,cv2.ROTATE_90_COUNTERCLOCKWISE)
img5 = cv2.transpose(img)

cv2.imshow("Muneeb", img)
cv2.imshow("Muneeb", img1)
cv2.imshow("Muneeb", img2)
cv2.imshow("Muneeb", img3)
cv2.imshow("Muneeb", img4)
cv2.imshow("Muneeb", img5)
cv2.waitKey(0)
cv2.destroyAllWindows()