import cv2
import numpy as np
import os

img1 = np.zeros((400, 400, 3), dtype=np.uint8)
cv2.rectangle(img1, (50, 100), (250, 300), (255, 255, 255), -1)

img2 = np.zeros((400, 400, 3), dtype=np.uint8)
cv2.circle(img2, (220, 200), 120, (255, 255, 255), -1)




and_img = cv2.bitwise_and(img1, img2)
or_img = cv2.bitwise_or(img1, img2)
xor_img = cv2.bitwise_xor(img1, img2)
not_img = cv2.bitwise_not(img1)
not_img2 = cv2.bitwise_not(img2)

h1 = np.hstack((img1,not_img))
h2 = np.hstack((img2,not_img2))
h3 = np.hstack((img1,img2,and_img))
h4 = np.hstack((img1,img2,or_img))
h5 = np.hstack((img1,img2,xor_img))
v = np.vstack((h1,h2))


list_name = [h3,h4,h5,v]

for name in list_name:
    cv2.imshow("BITWISE", name)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# cv2.imshow("NOT", v)
# cv2.imshow("AND", h3)
# cv2.imshow("OR", h4)
# cv2.imshow("XOR", h5)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


