# harr cascade face detection and classfication
#pre-trained, pick out features in image 
#like distance between two centroids in image 
#which features make up face and which features make
# an eye

import cv2
import numpy as np
from ultralytics import YOLO

model = YOLO("yolov8n.pt") #small, fast for webcam

PERSON_CLASS_ID = 0 #class id for peson is 0

cap = cv2.VideoCapture(0) #make use of camera
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

cap = cv2.VideoCapture(0) #make use of camera

if not cap.isOpened():
    raise Exception("Could not open webcam")

while True:
    r, frame = cap.read()
    
    results = model(frame, verbose=False)

    # Get first result because we only passed one frame
    result = results[0]

    # Loop through all detected boxes
    for box in result.boxes:
        # Class id detected by YOLO
        class_id = int(box.cls[0])

        # Confidence score
        confidence = float(box.conf[0])

        # Only keep person detections
        if class_id == PERSON_CLASS_ID and confidence >= 0.50:
            # Get bounding box coordinates
            x1, y1, x2, y2 = box.xyxy[0]
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)

            # Draw person bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 255), 3)

            # Show label and confidence
            label = f"Person {confidence:.2f}"
            cv2.putText(
                frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2
            )
    
    # convert image to grayscale then pass to face cascade
    #all locations of faces return by cascade
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    #scale factor large
    # It means OpenCV keeps resizing the image 
    # to detect faces of different sizes
    # large = fast detect, lower accuracy
    # small = slower detect but large accuracy
    # how many rectangles in proximity to determine
    # if face detected or not 3-6 good value
    # if 5 openCV needs 5 nearby detections
    # before it accepts something as face
    # top-left cornr (x,y)
    # (x+w, y+h) = bottom left corner
    # eyes=eye_cascade used to detect eyes inside face
    for (x,y,w,h) in faces:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (255,0,0), 5)
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame [y:y+h, x:x+w]
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.3, 5)
        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0,255,0),5 )
        cv2.imshow("Person + face detection", frame)
    if cv2.waitKey(1) & 0xff == ord('p'):
        break

cap.release() #release camera/resource
cv2.destroyAllWindows()