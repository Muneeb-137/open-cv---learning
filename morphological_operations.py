import cv2
import numpy as np

img = cv2.imread("images/brad_pitt.jpg")
img = cv2.resize(img, (400,400))

m = np.ones((5,5), np.int8)
k = np.ones((5,5), np.int8)
l = np.ones((5,5), np.int8)
q = np.ones((5,5), np.int8)
u = np.ones((5,5), np.int8)
#creates 5 x 5 matrix with 1's called kernel
print(m)


er = cv2.erode(img, m, iterations = 1)
op = cv2.morphologyEx(img, cv2.MORPH_OPEN, k, iterations= 1)
fill = cv2.morphologyEx(img,cv2.MORPH_CLOSE,l , iterations= 1  )
tp = cv2.morphologyEx(img,cv2.MORPH_TOPHAT, q, iterations = 1 )
gr = cv2.morphologyEx(img,cv2.MORPH_GRADIENT, u, iterations = 1 )
# shrinks objects makeswite bright image smaller 
# 1 means apply erosion once
# cv2.erode() needs a kernel 
# morphologyex removes white channels 
# morph_close removes small dark gaps/circles 
# gradient gives boundary of image
# dilate makes objects thicker
# tophat -hardness parts get removed, white details
# blackhat - shows dark details 

# Check each pixel along with its nearby pixels in this 5 by 5 area.

cv2.imshow("Muneeb", img)
cv2.imshow("Muneeb2", er)
cv2.imshow("Muneeb3", op)
cv2.imshow("Muneeb4", tp)
cv2.waitKey(0)
cv2.destroyAllWindows()