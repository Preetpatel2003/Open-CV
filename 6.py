import cv2

cap = cv2.VideoCapture(0)

while True:
    ret,frame= cap.read()

    if not ret:
        print("Issue In Fetching Frame")
        break

    cv2.imshow("frame",frame)

    key=cv2.waitKey(1)

    if key == ord("g"):
        grayimage=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        cv2.imwrite("Gray_image.jpg",grayimage)
        print("Image Successfully Clicked")

    elif key==ord("c"):
        cv2.imwrite("Color_Image.jpg",frame)
        print("Colour image Successfully Clicked")

    elif key == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()