import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    resizeframe = cv2.resize(frame, dsize=(800, 500))

    if not ret:
        print("issue in catching frames")
        break

    cv2.imshow("myframe", resizeframe)

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

    if key == ord("g"):
        cv2.imwrite("captured_image.jpg", resizeframe)
        print("Photo Clicked")

cap.release()
cv2.destroyAllWindows()