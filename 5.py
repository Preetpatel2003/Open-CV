import cv2

image = cv2.imread("img_3.png")

# resize image
resizeimage = cv2.resize(image, dsize=(800, 400))

# blur image
blurimage = cv2.GaussianBlur(resizeimage, (5, 5), sigmaX=5)

# gray image
grayimage = cv2.cvtColor(resizeimage, cv2.COLOR_BGR2GRAY)

# edge image
edgeimage = cv2.Canny(grayimage, threshold1=80, threshold2=200)

cv2.imshow("frame1", image)
cv2.imshow("frame2", resizeimage)
cv2.imshow("blur frame", blurimage)
cv2.imshow("gray image", grayimage)
cv2.imshow("edgeimage", edgeimage)

cv2.waitKey(0)
cv2.destroyAllWindows()