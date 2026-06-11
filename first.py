#read and show images and image frame wait 
import cv2

img1 = cv2.imread('images/brad_pitt.jpg') #image read
img2 = cv2.imread('images/Johnny_Depp.jpg') #images folder so use relative path

cv2.imshow("Muneeb Asif", img1)#creates block or window to show image,
cv2.imshow("Muneeb Asif 1", img1)
cv2.waitKey(0) #image frame wait, if zero doesnt close unless you press a key, time -ms and 0 pass keyboard any key press
#cv2.destroyAllWindows() #all windows close
cv2.destroyWindow("Muneeb Asif 1")#only close one window, use esc 
cv2.waitKey(0)
cv2.destroyAllWindows()


