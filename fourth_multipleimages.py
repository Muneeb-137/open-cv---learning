import cv2
import numpy as np
import os

# img = cv2.imread("images/Johnny_Depp.jpg")
# img = cv2.resize(img, (400,400))
# cv2.imshow("Muneeb",img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# img = cv2.imread("images/Johnny_Depp.jpg")
# print(img) #image is a table of pixels (255,255,255) -one pixel
# #OpenCV reads image and stores as NumPy Array
#2d
# v = np.array([[1,2,1,2], [1,2,1,2]])
# print(v)
# v1 = np.array([[1,2,3,1,2,3], [1,2,3,1,2,3]])
# print(v.shape)
# #3d
# v3 = np.array([
#     [[1,2,3], [1,2,3]], [[1,2,3], [1,2,3]]
# ])
# print(v3)
# print(v3.shape)

v= np.array([1,2,3,1,2,3])
print(np.hstack((v,v)))

img = cv2.imread("images/Johnny_Depp.jpg")
img = cv2.resize(img, (175,175))
h = np.hstack((img,img,img,img))
h1 = np.stack((img,img))
v1= np.vstack((h,h))
v2 = np.vstack((img,img))
cv2.imshow("Muneeb",v2)
cv2.waitKey(0)
cv2.destroyAllWindows()