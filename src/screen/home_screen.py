import streamlit as st
from pathlib import Path

from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home

BASE_DIR = Path(__file__).resolve().parents[2]
ASSETS_DIR = BASE_DIR / "assets"
def home_screen():
    header_home()
    style_base_layout()
    style_background_home()

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.image(ASSETS_DIR / "photo2.jpg", width=100)

        st.markdown(
            '<h2 style="color: black;">Student</h2>',
            unsafe_allow_html=True
        )

        if st.button(
            "Student Portal",
            type="primary",
            icon=":material/arrow_outward:",
            icon_position="right"
        ):
            st.session_state["login_type"] = "student"
            st.rerun()

    with col2:
        st.image(ASSETS_DIR / "photo1.jpg", width=100)

        st.markdown(
            '<h2 style="color: black;">Teacher</h2>',
            unsafe_allow_html=True
        )

        if st.button(
            "Teacher Portal",
            type="primary",
            icon=":material/arrow_outward:",
            icon_position="right"
        ):
            st.session_state["login_type"] = "teacher"
            st.rerun()