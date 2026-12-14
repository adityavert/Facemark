
import streamlit as st
from PIL import Image

def set_tab(tab):
    st.session_state.photo_tab = tab

@st.dialog("Add Photo")
def add_photo_dialog():

    if "attendance_images" not in st.session_state:
        st.session_state.attendance_images = []

    if "photo_tab" not in st.session_state:
        st.session_state.photo_tab = "camera"

    st.write("Add Classroom photos to scan for attendance")

    t1, t2 = st.columns(2)

    with t1:
        st.button(
            "Camera",
            type="primary" if st.session_state.get("photo_tab", "camera") == "camera" else "secondary",
            icon=":material/photo_camera:",
            width="stretch",
            on_click=set_tab,
            args=("camera",)
        )

    with t2:
        st.button(
            "Upload",
            type="primary" if st.session_state.get("photo_tab", "camera") == "upload" else "secondary",
            icon=":material/upload:",
            width="stretch",
            on_click=set_tab,
            args=("upload",)
        )

    if st.session_state.photo_tab == "camera":

        cam_photo = st.camera_input("Take Snapshot", key="dialog_cam")

        if cam_photo:
            st.session_state.attendance_images.append(
                Image.open(cam_photo).copy()
            )
            st.toast("Photo added successfully", icon=":material/check_circle:")
            st.rerun()

    else:

        upload_photo = st.file_uploader(
            "Upload Photos",
            type=["jpg", "jpeg", "png"],
            key="dialog_upload",
            accept_multiple_files=True
        )

        if upload_photo:
            for photo in upload_photo:
                st.session_state.attendance_images.append(
                    Image.open(photo).copy()
                )

            st.toast("Photos added successfully", icon=":material/check_circle:")
            st.rerun()

    st.divider()

    if st.button("Done", type="primary", width="stretch"):
        st.rerun()
