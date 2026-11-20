import streamlit as st
from PIL import Image
import numpy as np
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.header import header_dashboard
def student_screen():
    style_background_dashboard()
    style_base_layout()
    header_dashboard()
    c1=st.columns(1,vertical_alignment='center',gap='xxlarge')[0]
    with c1:
        if st.button("Go back to Home",type="primary",key='loginbackbtn'):
            st.session_state['login_type']=None
            st.rerun()
    st.header('Login Using FaceID',text_alignment='center')
    st.space()
    st.space()
    photo_source=st.camera_input("Position your face in the camera")
    if photo_source:
        np.array(Image.open(photo_source))
    