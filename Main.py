import cv2
# Load the Haar Cascade
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
# Start the video
cap=cv2.VideoCapture(0)
# If the Cam is opened
if not cap.isOpened():
    print("Couldn't access webcam")
    exit()
while True:
    # Capture frame by frame
    success,frame=cap.read()
    if not success():
        # Failed to capture the frames
        print("Cannot read the image")
        break
    # Convert the frames to grayscale
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    # Detect the faces on the grayscale frames
    faces=face_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=5,minSize(30,30))
    # Draw rectangles around the detected faces
    for(x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,0),5)
        # Display the result
        cv2.imshow("Face Detection",frame)
        # q-Quit the Application
        if cv2.waitKey(1)&0xFF==ord('q'):
            break
# Release the webcam
cap.release()
cv2.destroyAllWindows()