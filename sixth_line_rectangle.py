import cv2
import numpy as np

# #line on image 
# img = cv2.imread("images/President_Barack_Obama.jpg")
# img = cv2.resize(img, (400,400))
# new_img = cv2.line(img = img, 
# pt1 = (160,27), 
# pt2 = (232,27), 
# color = (255,0,0), 
# thickness = 2, 
# lineType = cv2.LINE_AA)
# cv2.imshow("Muneeb", new_img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # create circle 
# img2 = cv2.imread("images/brad_pitt.jpg")
# img2 = cv2.resize(img2, (400,400))

# new_image = cv2.circle (img = img2,
#     center = (180,205),
#     radius = 100,
#     color = (0,255,0),
#     thickness = 3,
#     lineType = cv2.LINE_4) #can use cv2.LINE or number

# cv2.imshow("Muneeb", new_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# create polygon 
img2 = cv2.imread("images/brad_pitt.jpg")
img2 = cv2.resize(img2, (400,400))

# new_image5 = cv2.polylines(img = img2,
#     pts = [np.array([[150,30], [95,70], [95,300], [250,300], [250,40]])],#pts = np.array([], [], [], [])
#     isClosed = True,
#     color = (0,255,0),
#     thickness = 3,
#     lineType = 8)
# cv2.imshow("Muneeb", new_image5)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# new_img3 = cv2.ellipse (img = img2,
#     center = (180,200),
#     axes = (75,105),
#     angle = -10,
#     startAngle = 0,
#     endAngle = 360,
#     color = (0,255,255),
#     thickness = 3,
#     lineType = 4 )

# cv2.imshow("Muneeb", new_img3)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
# #line on image 
img2 = cv2.imread("images/brad_pitt.jpg")
img2 = cv2.resize(img2, (400,400))

txt = cv2.putText(img = img2,
    text= "whats up",
    org= (110,23),
    fontFace = cv2.FONT_HERSHEY_DUPLEX ,
    fontScale = 0.8,
    color = (255,0,0),
    thickness = 2,
    lineType = cv2.LINE_AA,
    bottomLeftOrigin = False)

new_img2 = cv2.rectangle(img = txt, 
pt1 = (94,35), 
pt2 = (250,300), 
color = (255,0,0), 
thickness = 4, 
lineType = cv2.LINE_AA)

cv2.imshow("Muneeb", new_img2)
cv2.waitKey(0)
cv2.destroyAllWindows()

