import streamlit as st
from src.database.db import create_student,enroll_student_to_subject
from src.database.config import supabase
import time

@st.dialog("Enroll in Subject",width="medium")
def enroll_dialog():
    st.write('Enter the subject code to enroll')
    join_code=st.text_input('Subject Code',placeholder='P25CSXXX')
    if st.button('Enroll now',type='primary',width='stretch'):
        if join_code:
            res=supabase.table('subjects').select('subject_id,name,subject_code').eq('subject_code', join_code).execute()
            if res.data:
                subject=res.data[0]
                student_id=st.session_state.student_data['student_id']
                check=supabase.table('subject_students').select('*').eq('subject_id', subject['subject_id']).eq('student_id', student_id).execute()
                if check.data:
                    st.warning("You are already enrolled in this subject")
                else:
                    enroll_student_to_subject(student_id,subject['subject_id'])
                    st.success(f"You have been enrolled in {subject['name']} successfully")
                    time.sleep(1)
                    st.rerun()
            else:
                st.warning("No subject found with this code")
        else:
            st.warning("Enter a valid subject code")