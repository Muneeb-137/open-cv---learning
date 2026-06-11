import cv2
import numpy as np
import os

# img = cv2.imread("images/brad_pitt.jpg")
# img = cv2.resize(img, (400,400))
# cv2.imshow("Muneeb", img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

list_new = os.listdir(r"C:\Users\moiza\Documents\opencv - learning\images")

for name in list_new:
    path = "C:\\Users\\moiza\\Documents\\opencv - learning\\images"
    img_name = path + "\\" + name

    new_image = cv2.imread(img_name)
    new_image = cv2.resize(new_image, (300,300))
    cv2.imshow("Muneeb", new_image)
    cv2.waitKey(2000)
    cv2.destroyAllWindows()

