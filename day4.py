# import cv2
#
# face_cascade=cv2.CascadeClassifier(
#     cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
#
# img=cv2.imread("img_2.png")
#
# gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#
# face_detect=face_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=5)
#
# print(face_detect)
#
# for (x,y,w,h) in face_detect:
#
#     cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
#
# cv2.imshow("Image",img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# -----------------------------------------(2)-------------------------------------------------------

import cv2

face_cascade=cv2.CascadeClassifier(
     cv2.data.haarcascades+"haarcascade_frontalface_default.xml")

cap=cv2.VideoCapture(0)

while True:

    ret,frame=cap.read()

    if not ret:
        print("Issue In Fetching frame")
        break

    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)

    face_detect=face_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=5)

    for (x,y,w,h) in face_detect:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),3)

    cv2.imshow("Face Detcation",frame)

    key=cv2.waitKey(1)
    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()



