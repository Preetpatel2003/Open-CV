import cv2

cap = cv2.VideoCapture(0)

fourcc = cv2.VideoWriter_fourcc(*'XVID')

recording = False
out = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Camera", frame)

    key = cv2.waitKey(1)

    # start recording
    if key == ord('s'):
        print("Start Recording")
        recording = True
        out = cv2.VideoWriter('video.avi', fourcc, 20.0, (640, 480))

    # stop recording
    elif key == ord('p'):
        print("Stop Recording")
        recording = False
        if out is not None:
            out.release()

    # quit
    elif key == ord('q'):
        break

    # save frames only if recording
    if recording:
        out.write(frame)

cap.release()

if out is not None:
    out.release()

cv2.destroyAllWindows()