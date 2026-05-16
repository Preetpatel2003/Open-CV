import streamlit as st
import cv2
import tempfile

st.title("INFOLABZ IT SERVICES PVT LTD")
st.subheader("DATA SCIENCE ASSIGNMENT | 03 APRIL 2026")

# ===== MENU =====
task = st.selectbox(
    "Choose Task",
    ["Capture Image", "Record Video", "Open Live Feed", "Exit"]
)

frame_window = st.image([])

# ===== TASK 1: CAPTURE IMAGE =====
if task == "Capture Image":
    st.write("### Capture Image")

    img_choice = st.radio(
        "Select Image Type",
        ["Normal Image", "Blurred Image", "Mirrored Selfie"]
    )

    start = st.button("Start Camera")
    capture = st.button("Capture Image")

    if start or capture:
        cap = cv2.VideoCapture(0)

        ret, frame = cap.read()

        if ret:
            display_frame = frame.copy()

            if img_choice == "Blurred Image":
                display_frame = cv2.GaussianBlur(frame, (25, 25), 0)

            elif img_choice == "Mirrored Selfie":
                display_frame = cv2.flip(frame, 1)

            frame_rgb = cv2.cvtColor(display_frame, cv2.COLOR_BGR2RGB)
            frame_window.image(frame_rgb)

            if capture:
                if img_choice == "Normal Image":
                    cv2.imwrite("image.jpg", frame)
                elif img_choice == "Blurred Image":
                    cv2.imwrite("blurred_image.jpg", display_frame)
                elif img_choice == "Mirrored Selfie":
                    cv2.imwrite("selfie.jpg", display_frame)

                st.success("Image saved successfully!")

        cap.release()

# ===== TASK 2: RECORD VIDEO =====
elif task == "Record Video":
    st.write("### Record Video")

    video_choice = st.radio(
        "Select Video Type",
        ["Normal Video", "Grayscale Video"]
    )

    record = st.checkbox("Start Recording")

    if record:
        cap = cv2.VideoCapture(0)

        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        temp_file = tempfile.NamedTemporaryFile(delete=False)

        if video_choice == "Normal Video":
            out = cv2.VideoWriter(temp_file.name, fourcc, 20.0, (640, 480))
        else:
            out = cv2.VideoWriter(temp_file.name, fourcc, 20.0, (640, 480), False)

        st.info("Recording... Uncheck to stop")

        while record:
            ret, frame = cap.read()
            if not ret:
                break

            if video_choice == "Grayscale Video":
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                out.write(gray)
                frame_window.image(gray, channels="GRAY")
            else:
                out.write(frame)
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_window.image(frame_rgb)

            if not st.session_state.get("Start Recording", True):
                break

        cap.release()
        out.release()
        st.success("Video saved successfully!")

# ===== TASK 3: LIVE FEED =====
elif task == "Open Live Feed":
    st.write("### Live Camera Feed")

    filter_mode = st.selectbox(
        "Select Filter",
        ["Normal", "Grayscale", "Blur"]
    )

    run = st.checkbox("Start Live Feed")

    if run:
        cap = cv2.VideoCapture(0)

        while run:
            ret, frame = cap.read()
            if not ret:
                break

            if filter_mode == "Grayscale":
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                frame_window.image(frame, channels="GRAY")

            elif filter_mode == "Blur":
                frame = cv2.GaussianBlur(frame, (25, 25), 0)
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_window.image(frame)

            else:
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_window.image(frame)

        cap.release()

# ===== TASK 4: EXIT =====
elif task == "Exit":
    st.warning("Exiting the program. Goodbye!")