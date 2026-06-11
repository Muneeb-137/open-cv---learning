import numpy as np
import cv2
import os

list = os.listdir(r"C:\Users\moiza\Documents\opencv - learning\images")

for image in list: 
    path = "C:\\Users\\moiza\\Documents\\opencv - learning\\images"
    image_final = path + "\\" + image 
    image_finale = cv2.imread(image_final)
    
    cv2.imshow("images", image_finale)
    cv2.waitKey(0)
    cv2.destroyAllWindows()