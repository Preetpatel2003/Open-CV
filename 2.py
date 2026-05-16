import cv2

image = cv2.imread("1.jpg")
cv2.putText(image,"I.P.S.",(550,100),cv2.FONT_HERSHEY_SCRIPT_COMPLEX,2,(0,0,0),2)
cv2.imshow("Arjun",image)
cv2.waitKey(0)
cv2.destroyAllWindows()