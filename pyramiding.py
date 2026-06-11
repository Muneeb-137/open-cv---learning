import cv2
import numpy as np
import os

#pyramiding is used for detailing 
img = cv2.imread("images/brad_pitt.jpg")
img = cv2.resize(img, (300,300))
# new_img = cv2.pyrDown(img)
# new_img2 = cv2.pyrDown(new_img)
# new_img3 = cv2.pyrDown(new_img2)
new_img4 = cv2.pyrUp(img)
new_img5 = cv2.pyrUp(new_img4)


# cv2.imshow("Muneeb1", img)
# cv2.imshow("Muneeb2", new_img)
# cv2.imshow("Muneeb3", new_img2)
# cv2.imshow("Muneeb4", new_img3)
cv2.imshow("Muneeb4", new_img4)
cv2.imshow("Muneeb4", new_img5)
cv2.waitKey(0)
cv2.destroyAllWindows()





