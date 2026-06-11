 #resize image
import cv2 #to wrok on open cv
import numpy as np 
import numpy
import os

# img3 = cv2.imread("images/morgan freeman.jpg")
# re_img = cv2.resize(img3, (300,550))
# cv2.imshow("Muneeb asif final", re_img)

# cv2.waitKey()

#single frame with mutiples images



list_name = os.listdir(r"C:\Users\moiza\Documents\opencv - learning\images")

for name in list_name:
    path = "C:\\Users\\moiza\\Documents\\opencv - learning\\images"
    img_name = path + "\\" + name
    img = cv2.imread(img_name)
    
    img = cv2.resize(img, (300,300))
    cv2.imshow("Muneeb", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()