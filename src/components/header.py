import streamlit as st
from pathlib import Path
import base64

BASE_DIR = Path(__file__).resolve().parents[2]
ASSETS_DIR = BASE_DIR / "assets"

def header_home():
    image_path = ASSETS_DIR / "photo3.png"

    with open(image_path, "rb") as f:
        image = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <div style="width:100%; display:flex; justify-content:center;">
            <img src="data:image/png;base64,{image}" width="150">
        </div>
        <h1 style="text-align:center; font-weight:bold;">FACEMARK</h1>
        """,
        unsafe_allow_html=True
    )
def header_dashboard():

    
    st.markdown("""
        <style>
        .erp-brand {
            display: flex;
            align-items: center;
            gap: 10px;
            padding:10px;
            margin:0;
        }
        .stApp {
            background: #8B6C5C !important;
        }

        .erp-brand img {
            width: 45px;
            height: 45px;
            object-fit: contain;
        }

        .erp-brand span {
            font-size: 24px;
            font-weight: bold;
            color: white;
        }
        </style>

        <div class="erp-brand">
            <img src="https://dfhe5ze0n4pxu.cloudfront.net/College/Logos/Logo-1721323872175.jfif">
            <span>PESCE</span>
        </div>
    """, unsafe_allow_html=True)