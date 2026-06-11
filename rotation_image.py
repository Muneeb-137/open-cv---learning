import cv2
import numpy as np 
import os

org_img = cv2.imread("images/morgan freeman.jpg")
res_img = cv2.resize(org_img, (250,250))
w,h = org_img.shape[0] , res_img.shape[1]

matrix = cv2.getRotationMatrix2D((w/2, h/2), 30, 1)
#take matrix of original image and new one here and
#merge to create rotated image
new_rot_img = cv2.warpAffine(res_img, matrix,(w,h))
cv2.imshow("Muneeb", org_img)
cv2.imshow("Muneeb resize", res_img)
cv2.imshow("rotated", new_rot_img)
cv2.waitKey(0)
cv2.destroyAllWindows()




