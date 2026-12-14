import streamlit as st
# def header_home():
#     logo_url="https://dfhe5ze0n4pxu.cloudfront.net/College/Logos/Logo-1721323872175.jfif"
#     st.markdown(f"""
#         <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px">
#             <img src='{logo_url}' style='height:100px;'/>
#             <h3 style='text-align:center;color:#E03FF'>PES College of Engineering<br/>ERP</h3>

    
# """,unsafe_allow_html=True)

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