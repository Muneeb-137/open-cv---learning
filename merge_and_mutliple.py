import cv2
import numpy as np
import os

# my_list = os.listdir(r"C:\Users\moiza\Documents\opencv - learning\images")

# for name in my_list:
#     path = "C:\\Users\\moiza\\Documents\\opencv - learning\\images"
#     new_name = path + "\\" + name

#     new_image = cv2.imread(new_name)
#     new_image = cv2.resize(new_image, (400,400))
#     cv2.imshow("Muneeb", new_image)
#     cv2.waitKey(1000)
#     cv2.destroyAllWindows()

img_new10 = cv2.imread("images/brad_pitt.jpg")
img_new10 = cv2.resize(img_new10, (250,250))
h = np.hstack((img_new10,img_new10))
v = np.vstack((h,h))
cv2.imshow("Muneeb", v)
cv2.waitKey(0)
cv2.destroyAllWindows()