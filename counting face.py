import cv2

face_cascade = cv2.CascadeClassifier('/Users/hethaksh/Desktop/python course/Tracking/haarcascade_frontalface_default copy.xml')

cap=cv2.VideoCapture(0,cv2.CAP_AVFOUNDATION)
if not cap.isOpened():
    print("Couldn't open the webcam")
    exit()
    
while True:
    
    ret, frame = cap.read()
    
    if not ret:
        print("Error, failed to capture image")
        break
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    
    for (x, y, w, h) in faces:
        
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(frame, f"Number of faces: {len(faces)}", (10, 30), font, 1, (255, 0, 0), 2, cv2.LINE_AA)
    
    cv2.imshow('Face Tracking and Counting', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
cap.release()
cv2.destroyAllWindows()
    
    
    