import streamlit as st
def header_home():
    logo_url="https://dfhe5ze0n4pxu.cloudfront.net/College/Logos/Logo-1721323872175.jfif"
    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px">
            <img src='{logo_url}' style='height:100px;'/>
            <h3 style='text-align:center;color:#E03FF'>PES College of Engineering<br/>ERP</h3>


""",unsafe_allow_html=True)