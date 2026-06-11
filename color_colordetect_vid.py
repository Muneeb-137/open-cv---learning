import numpy as np
import cv2

cap = cv2.VideoCapture(0) #make use of camera

while True:
    r, frame = cap.read()
    width = int(cap.get(3))
    height = int(cap.get(4))
    
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # now extract a colour from an image
    lower_blue = np.array([90,50,50])
    upper_blue = np.array([130,255,255])
    
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    #if pixel value is between lower and upper
    #mask_pixel = 255 - white else black
    #each pixel is hsv has hue, saturation, value
    #is h between 90-130, s between 50-255, v 50-255
    #if all between white else black
    
    result = cv2.bitwise_and(frame, frame, mask = mask)
    # applies mask to original camera frame
    #keeps only parts of original image where mask is white
    #everything else is black
    #other- keep frame pixels where mask is white
    cv2.imshow("frame", result)
    if cv2.waitKey(1) & 0xff == ord('p'):
        break
    
    #if user preeses p stop the loop

cap.release() #release camera/resource
cv2.destroyAllWindows()