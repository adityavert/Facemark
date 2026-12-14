
import streamlit as st
from src.pipelines.voice_pipeline import process_bulk_audio
import pandas as pd
from datetime import datetime
from src.components.dialog_attendance_result import show_attendance_result
from src.database.config import supabase


@st.dialog("Voice Attendance")
def voice_attendance_dialog(selected_subject_id):

    st.write("Record audio of students saying I am present")

    audio_data = st.audio_input("Record Classroom audio")

    if st.button("Analyze Audio", width="stretch", type="primary"):

        if audio_data is None:
            st.warning("Please record audio first.")
            st.stop()

        with st.spinner("Processing Audio Data..."):

            enrolled_res = (
                supabase.table("subject_students")
                .select("*, students(*)")
                .eq("subject_id", selected_subject_id)
                .execute()
            )

            enrolled_students = enrolled_res.data

            if not enrolled_students:
                st.warning("No students enrolled in this course")
                st.stop()

            candidates_dict = {
                int(s["students"]["student_id"]):
                s["students"]["voice_embedding"]
                for s in enrolled_students
                if s["students"]
                and s["students"].get("voice_embedding")
            }

            if not candidates_dict:
                st.error("No enrolled students have voice profiles registered")
                st.stop()

            audio_bytes = audio_data.getvalue()

            detected_scores = process_bulk_audio(
                audio_bytes,
                candidates_dict
            )

            results = []
            attendance_to_log = []

            current_timestamp = datetime.now().strftime(
                "%Y-%m-%dT%H:%M:%S"
            )

            for node in enrolled_students:

                student = node["students"]

                if not student:
                    continue

                student_id = int(student["student_id"])

                score = detected_scores.get(student_id, 0.0)

                is_present = student_id in detected_scores

                results.append({
                    "Name": student["name"],
                    "ID": student_id,
                    "Source": round(score, 3) if is_present else "-",
                    "Status": "☑️Present" if is_present else "❌Absent"
                })

                attendance_to_log.append({
                    "student_id": student_id,
                    "subject_id": selected_subject_id,
                    "timestamp": current_timestamp,
                    "is_present": is_present
                })

            st.session_state.voice_attendance_results = (
                pd.DataFrame(results),
                attendance_to_log
            )

    if st.session_state.get("voice_attendance_results"):

        st.divider()

        df_results, logs = st.session_state.voice_attendance_results

        show_attendance_result(df_results, logs)
