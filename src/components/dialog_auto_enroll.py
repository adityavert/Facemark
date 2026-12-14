import time

import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase
@st.dialog('Quick Enrollment')
def auto_enroll_dialog(subject_code):
    student_id=st.session_state.student_data['student_id']
    res=supabase.table('subjects').select('subject_id,name').eq('subject_code', subject_code).execute()
    if not res.data:
        st.warning("No subject found with this code")
        if st.button("Close"):
            st.query_params.clear()
            st.rerun()
        return
    subject=res.data[0]
    check=supabase.table('subject_students').select('*').eq('subject_id', subject['subject_id']).eq('student_id', student_id).execute()
    if check.data:
        st.info(f"You are already enrolled in {subject['name']}")
        if st.button("Close"):
            st.query_params.clear()
            st.rerun()
        return
    st.markdown(f'Would you like to enroll in the subject: **{subject["name"]}**?')
    col1,col2=st.columns(2)
    with col1:
        if st.button('No Thanks'):
            st.query_params.clear()
            st.rerun()
    with col2:
        if st.button('Enroll Now',type='primary'):
            enroll_student_to_subject(student_id,subject['subject_id'])
            st.success(f"You have been enrolled in {subject['name']} successfully")
            st.query_params.clear()
            time.sleep(2)
            st.rerun()