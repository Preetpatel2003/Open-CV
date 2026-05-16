import streamlit as st
import numpy as np
import cv2

canvas = np.ones((600,600,3),dtype="uint8")*255

# draw line
# cv2.line(canvas,(0,400),(100,400),(0,0,0),3)

# rectangle
# cv2.rectangle(canvas,(20,20),(100,100),(255,0,0),1)

# cv2.rectangle(canvas,(60,60),(400,200),(0,255,0),-3)

# cv2.circle(canvas,(40,100),50,(140,90,255),3)

# cv2.arrowedLine(canvas,(300,500),(200,300),(0,0,0),3)

cv2.putText(canvas,"P",(10,520),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)
cv2.putText(canvas,"R",(70,580),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)
cv2.putText(canvas,"E",(130,520),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)
cv2.putText(canvas,"E",(190,580),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)
cv2.putText(canvas,"T",(250,520),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)
cv2.putText(canvas,"P",(350,520),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)
cv2.putText(canvas,"A",(410,580),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)
cv2.putText(canvas,"T",(470,520),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)
cv2.putText(canvas,"E",(530,580),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)
cv2.putText(canvas,"L",(580,520),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),3)

cv2.imshow("canvas",canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()