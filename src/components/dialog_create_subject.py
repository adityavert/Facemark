import streamlit as st
from src.database.db import create_subject
@st.dialog("Add New Subject")
def create_subject_dialog(teacher_id):
    st.write("Enter the details of new Course:")
    sub_id=st.text_input("Course ID",placeholder="P25CSXXX")
    sub_name=st.text_input("Course Name",placeholder="Introduction to CSE")
    sub_section=st.text_input("Section",placeholder="A")
    if st.button("Create Subject",icon=":material/add_circle:",width='stretch'):
        if sub_id and sub_name and sub_section:
            try:
                create_subject(sub_id,sub_name,sub_section,teacher_id)
                st.toast("Subject Created Successfully!",icon=":material/check_circle:")
                st.rerun()
            except Exception as e:
                st.error(f"Error creating subject: {str(e)}")
        else:
            st.error("Please fill in all fields.")