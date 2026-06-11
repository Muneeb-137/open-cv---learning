import cv2
import numpy as np

img = cv2.imread("images/brad_pitt.jpg")
img = cv2.resize(img, (350,350))
print(img.shape)

new_image = cv2.Canny(img, 200,200, apertureSize=3, L2gradient=False)
#takes image and theshold 1 and 2
#apperature size - size of sobel kernel inside canny
#small apperature detects more tiny/noisy edges
#larger app-opencv checks larger area around pixel
#large looks at larger area around each pixel
#l2 gradient = true more accurate especially for diagonal
#false = |Gx| + |Gy|, True = sqrt(Gx² + Gy²)
#l2 - when open cv checks edge looks for chnage in
#x and y direction - controls edge strength
print(new_image.shape)

cv2.imshow("Muneeb", img)
cv2.imshow("Outline", new_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
#gets outline of image without colour 
#use canny for edge detecction



