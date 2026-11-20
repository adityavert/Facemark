import streamlit as st
#from src.components.header import header_dashboard
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.database.db import check_teacher_exists,create_teacher,teacher_login
def teacher_screen():
    style_background_dashboard()
    style_base_layout()

    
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
    if "teacher_data" in st.session_state:
        teacher_dashboard()
    elif 'teacher_login_type' not in st.session_state or st.session_state.teacher_login_type=='login':
        teacher_screen_login()
    elif st.session_state.teacher_login_type=='register':
        teacher_screen_register()

def teacher_dashboard():
    teacher_data=st.session_state.teacher_data
    st.header(f"Welcome, {teacher_data['name']}")

def login_teacher(username,password):
    if not username or not password:
        return False
    teacher=teacher_login(username,password)
    if teacher:
        st.session_state.user_role='teacher'
        st.session_state.teacher_data=teacher
        st.session_state.is_logged_in=True
        return True
    return False

def teacher_screen_login():
    c1=st.columns(1,vertical_alignment='center',gap='xxlarge')[0]
    with c1:
        if st.button("Go back to Home",type="primary",key='loginbackbtn'):
            st.session_state['login_type']=None
            st.session_state['teacher_login_type']='login'
            st.rerun()
        #header_dashboard()
    st.header("Login with your credentials",text_alignment='center')
    st.space()
    st.space()
    teacher_username=st.text_input("Enter username",placeholder='username')
    teacher_pass=st.text_input("Enter Password",type="password",placeholder="password")
    st.divider()
    btnc1,btnc2=st.columns(2)
    with btnc1:
        if st.button("Login",icon=":material/passkey:",width='stretch'):
            if login_teacher(teacher_username,teacher_pass):
                st.toast("Welcome Back!",icon='😀')
                import time
                time.sleep(1)
                st.rerun()
            else:
                st.error("Invalid Username or Password")
    with btnc2:
        if st.button("Register Now",icon=":material/passkey:",width='stretch'):
            st.session_state.teacher_login_type='register'
            st.rerun()


def register_teacher(teacher_username, teacher_name, teacher_pass, teacher_pass_confirm):

    if not all([teacher_username, teacher_name, teacher_pass, teacher_pass_confirm]):
        return False, "All fields are required!"

    if check_teacher_exists(teacher_username):
        return False, "Username already taken!"

    if teacher_pass != teacher_pass_confirm:
        return False, "Passwords don't match!"

    try:
        create_teacher(teacher_username, teacher_pass, teacher_name)
        return True, "Successfully created! Login now."

    except Exception as e:
        print(f"Teacher registration error: {e}")
        return False, "Unexpected error occurred!"



def teacher_screen_register():
    c1=st.columns(1,vertical_alignment='center',gap='xxlarge')[0]
    with c1:
        if st.button("Go back to Home",type="primary",key='loginbackbtn'):
            st.session_state['teacher_login_type']='login'
            st.session_state['login_type']=None
            st.rerun()
            #header_dashboard()
        st.header("Register your Teacher Profile",text_alignment='center')
        st.space()
        st.space()
        teacher_username=st.text_input("Username",placeholder='Enter Your Username')
        teacher_name=st.text_input("Name",placeholder='Enter Your Name')
        teacher_pass=st.text_input("Password",type="password",placeholder="Enter Your Password")
        teacher_pass_confirm=st.text_input("Confirm password",type='password',placeholder='Enter Your Password')
        st.divider()
        btnc1,btnc2=st.columns(2)
        with btnc1:
            if st.button("Register Now",icon=":material/passkey:",width='stretch'):
                success,message=register_teacher(teacher_username,teacher_name,teacher_pass,teacher_pass_confirm)
                if success:
                    st.success(message)
                    import time
                    time.sleep(2)
                    st.session_state.teacher_login_type="login"
                    st.rerun()
                else:
                    st.error(message)
        with btnc2:
            if st.button("Login Instead",icon=":material/passkey:",width='stretch'):
                st.session_state.teacher_login_type='login'
                st.rerun()