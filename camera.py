import cv2
import time

stream = cv2.VideoCapture(0)
frameCount = 0

if not stream.isOpened():
    print("camera not found")
    exit()
    

while(True):
    ret, frame = stream.read()
    if not ret:
        print("no more stream")
        break

    newFrame = cv2.resize(frame, (32, 32))

    if frameCount % 90 == 0:
        cv2.imwrite(f"frames/frame_{frameCount / 90}.jpg", newFrame)
        
    frameCount += 1
    cv2.imshow("webcam", frame)

    if cv2.waitKey(1) == ord('q'):
        break

stream.release()
cv2.destroyAllWindows()