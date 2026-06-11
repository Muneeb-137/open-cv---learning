import cv2
import numpy as np

img = cv2.imread("images/brad_pitt.jpg")
img = cv2.resize(img, (400,400))
print(img.shape)



new = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
new2 = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

print(new.shape)
print(new2.shape)
new = cv2.cvtColor(new, cv2.COLOR_GRAY2BGR)
new2 = cv2.cvtColor(new2, cv2.COLOR_HSV2BGR)


h = np.hstack((img,new,new2))
v = np.vstack((img, new, new2))
# cv2.imshow("Muneeb", img)
# cv2.imshow("Muneeb2", new)
# cv2.imshow("Muneeb3", new2)
cv2.imshow("Muneeb1", h)
cv2.imshow("Muneeb2", v)
cv2.waitKey(0)
cv2.destroyAllWindows()

