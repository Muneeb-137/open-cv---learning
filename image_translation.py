import cv2
import numpy as np

# ------Image Translation (crop)-----

img = cv2.imread("images/brad_pitt.jpg")
img = cv2.resize(img, (500,500))

# kernel matrix and merge so image can be translated

m = np.float32([[1,0,175], [0,1,125]])
# this means new x = x + 100 = 100 pixels right
# new y = y + 50 = 50 pixels down

new = cv2.warpAffine(img, m, (350,350))
# warpAffine() - transform image using matrix m
#output size of image will be 500 x 500

cv2.imshow("Muneeb", img)
cv2.imshow("Muneeb", new)
cv2.waitKey(0)
cv2.destroyAllWindows()

#Affine transform - rotate image
# we need transformation matrix



