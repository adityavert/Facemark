import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout,style_background_home
def home_screen():
    header_home()
    style_base_layout()
    style_background_home()
    col1,col2=st.columns(2,gap="large")
    with col1:
        st.image("photo2.jpg",width=100)
        st.markdown(
        '<h2 style="color: black;">I am Student</h2>',
        unsafe_allow_html=True
        )
        if st.button("Student Portal",type='primary',icon=':material/arrow_outward:',icon_position='right'):
            st.session_state['login_type']='student'
            st.rerun()
    with col2:
        st.image("photo1.jpg",width=100)
        st.markdown(
        '<h2 style="color: black;">I am Teacher</h2>',
        unsafe_allow_html=True
    )
        if st.button("Teacher Portal",type='primary',icon=':material/arrow_outward:',icon_position='right'):
            st.session_state['login_type']='teacher'
            st.rerun()
    footer_home()