import streamlit as st
import cv2
import numpy as np
from PIL import Image

# Page settings
st.set_page_config(page_title="OpenCV Web App", page_icon="📷", layout="wide")

# Custom CSS


# Header
st.title("📷 OpenCV Professional Web App")
st.write("Camera | Photo Capture | Image Processing using Streamlit")

# Sidebar menu
option = st.sidebar.radio("Navigation", [
    "Home",
    "Start Camera",
    "Live Camera",
    "Capture Photo",
    "Image Processing"
])

# Home Page
if option == "Home":
    st.subheader("Welcome to OpenCV Web Application")
    st.write("""
    This application includes:
    - Start Camera
    - Live Camera
    - Capture Photo
    - Image Processing
    """)

    col1, col2 = st.columns(2)
    col1.image("https://cdn-icons-png.flaticon.com/512/2920/2920244.png", width=200)
    col2.image("https://cdn-icons-png.flaticon.com/512/685/685655.png", width=200)

# Start Camera
elif option == "Start Camera":
    st.subheader("Start Camera")
    if st.button("Open Camera"):
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        if ret:
            st.image(frame, channels="BGR")
        else:
            st.error("Camera not working")
        cap.release()
        cv2.destroyAllWindows()

# Live Camera
elif option == "Live Camera":
    st.subheader("Live Camera")
    run = st.checkbox("Start Live Camera")
    frame_window = st.image([])
    cap = cv2.VideoCapture(0)

    while run:
        ret, frame = cap.read()
        if not ret:
            st.error("Camera error")
            break
        frame = cv2.resize(frame, (800, 500))
        frame_window.image(frame, channels="BGR")

    cap.release()
    cv2.destroyAllWindows()

# Capture Photo
elif option == "Capture Photo":
    st.subheader("Capture Photo")
    cap = cv2.VideoCapture(0)

    if st.button("Capture Photo"):
        ret, frame = cap.read()
        if ret:
            cv2.imwrite("photo.jpg", frame)
            st.image(frame, channels="BGR")
            st.success("Photo Saved Successfully")
        else:
            st.error("Camera error")



    cap.release()
    cv2.destroyAllWindows()


# Image Processing
elif option == "Image Processing":
    st.subheader("Image Processing")
    file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

    if file is not None:
        image = Image.open(file)
        img = np.array(image)

        col1, col2 = st.columns(2)

        resize = cv2.resize(img, (800, 400))
        blur = cv2.GaussianBlur(resize, (5, 5), 5)
        gray = cv2.cvtColor(resize, cv2.COLOR_BGR2GRAY)
        edge = cv2.Canny(gray, 80, 200)

        col1.image(resize, caption="Resized Image")
        col1.image(blur, caption="Blur Image")

        col2.image(gray, caption="Gray Image")
        col2.image(edge, caption="Edge Detection")