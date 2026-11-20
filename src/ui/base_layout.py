import streamlit as st
def style_background_home():
    st.markdown("""
<style>
    .stApp{
        background:#8B6C5C !important;    
    }
    .stApp div[data-testid="stColumn"]{
        background-color:#FFFFFF !important;
        padding:2.5rem !important;
        border-radius:5rem !important;
        }
</style>

""",unsafe_allow_html=True)

def style_background_dashboard():
    st.markdown("""
<style>
    .stApp{
        background:#E03FF !important;    
    }
</style>

""",unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Agrave+Pro:wght@100..700&family=Cinzel:wght@400..900&family=Outfit:wght@100..900&display=swap');        
            @import url('https://fonts.googleapis.com/css2?family=Agrave+Pro:wght@100..700&family=Outfit:wght@100..900&display=swap');
            /* Hide Streamlit header */
            [data-testid="stHeader"] {
                display: none !important;
            }

            /* Hide Streamlit toolbar (Deploy and menu) */
            [data-testid="stToolbar"] {
                display: none !important;
            }

            /* Hide top-right decoration */
            [data-testid="stDecoration"] {
                display: none !important;
            }

            /* Hide hamburger menu */
            #MainMenu {
                display: none !important;
            }

            /* Hide footer */
            footer {
                display: none !important;
            }

            /* Remove unnecessary top spacing */
            .block-container {
                padding-top: 1.5rem !important;
            }
            h1{
                font-family:'Cinzel',serif !important;
                color:#FFFFFF !importatnt;
                font-size:3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }
            h2{
                font-family:'Cinzel',sans-serif !important;
                font-size:2rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }
            h3{
                font-family:'Cinzel',sans-serif !important;
                color:#FFFFFF !important
                font-size:3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }
            h4,p,span{
                font-family:'Cinzel',sans-serif;
            }
            button{
                body-radius:1.5rem !important;
                background:#5B3E31 !important;
                color:white !important;
                padding:10px 20px !imporant;
                border:none !important;
                transition:transform 0.25s ease-in-out !important;
            }
            button[kind="secondary"]{
                body-radius:1.5rem !important;
                background:#6A4A3A !important;
                color:white !important;
                padding:10px 20px !important;
                border:none !important;
                transition:transform 0.25s ease-in-out !important;
            }
            button[kind="tertiary"]{
                body-radius:1.5rem !important;
                background:black !important;
                color:white !important;
                padding:10px 20px !important;
                border:none !important;
                transition:transform 0.25s ease-in-out !important;
            }
            button:hover{
                transform:scale(1.05)
            }

        </style>
    """, unsafe_allow_html=True)
