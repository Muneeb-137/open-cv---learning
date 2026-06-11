import cv2
import numpy as np 
import os

#kernel matrix manipulates and multiplies 
# kernel matrix x original image/dataset 
#new image gives you blurred image

# org_img = cv2.imread("images/brad_pitt.jpg")
# res_img = cv2.resize(org_img, (200,200))

# #as you increase kernal matrix which is (1,1)
# #blur will increase
# #median uses middle pixel value
# #gaussian uses weighted average blur
# #bilateral filter smooths smilar colors only 
# g = cv2.GaussianBlur(res_img, (7,7), 0)
# m = cv2.medianBlur(res_img, 5)
# #src, kernel size
# b = cv2.bilateralFilter(res_img,9,75,75 )
# #src, d/bilateral matrix, sigma color, sigma space
# h = np.hstack((res_img, g, m,b))


# cv2.imwrite("new3_image.png", res_img)
# #saves image into folder 


# cv2.imshow("wscube",h )
# cv2.waitKey(0)
# cv2.destroyAllWindows()

org_img = cv2.imread("images/brad_pitt.jpg")
res_img = cv2.resize(org_img, (200,200))

img_with_border = cv2.copyMakeBorder(res_img, 30,30,30,30,borderType =cv2.BORDER_CONSTANT, value = (0,0,255) )
#src, top bottom left right, border type, dst, value
#value can be integer like 2 (0(dark)-255(white))
#or value can be in form (0,255,255) - bgr
cv2.imshow("Muneeb", img_with_border)
cv2.waitKey(0)
cv2.destroyAllWindows()