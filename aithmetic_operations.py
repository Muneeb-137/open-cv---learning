import cv2
import numpy as np
import os

img1 = cv2.imread("images/brad_pitt.jpg")
img2 = cv2.imread("images/Johnny_Depp.jpg")

img1 = cv2.resize(img1, (400,400))
img2 = cv2.resize(img2, (400,400))

#display two images together 1 for all can see both half half
# new_img = cv2.addWeighted(src1 = img1,
#     alpha = 0.5,
#     src2 = img2,
#     beta =0.5,
#     gamma=0 )

print(img1.shape)#get height width channels img1
print(img2.shape)#get height width channels img2
new_img2 = cv2.subtract(img1,img2)
#subtracts color values inside each pixel
#eg. [200,150,50]-[180,70,20]= [20,80,30]



cv2.imshow("Muneeb", new_img2)
cv2.waitKey(0)
cv2.destroyAllWindows()