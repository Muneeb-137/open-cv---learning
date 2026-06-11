import cv2
import numpy as np


new_img = np.ones((500,500,3), np.uint8)*255
# creates image where each pixel value is 1
# zeros creates image where each pixel value is 0
# unsigned so no negative integer 8 bits 0-255
# *255 since every pixel is 255

cv2.imshow("Muneeb1", new_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
