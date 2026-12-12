import streamlit as st

st.set_page_config(
    page_title="Smart Student Planner",
    page_icon="📚",
    layout="centered",
)

st.title("📚 Smart Student Planner")
st.write("Plan your study time and see how many hours you can dedicate to each subject.")

st.subheader("Your study details")

number_of_subjects = st.slider(
    "How many subjects do you need to study?",
    min_value=1,
    max_value=15,
    value=5,
    step=1,
)

daily_study_hours = st.slider(
    "How many hours can you study each day?",
    min_value=1,
    max_value=16,
    value=4,
    step=1,
)

days_until_exam = st.slider(
    "How many days are left until your exams?",
    min_value=1,
    max_value=120,
    value=30,
    step=1,
)

total_hours = daily_study_hours * days_until_exam
hours_per_subject = total_hours / number_of_subjects

st.divider()
st.subheader("Your study plan")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total available study hours", f"{total_hours} hrs")

with col2:
    st.metric("Hours per subject", f"{hours_per_subject:.1f} hrs")

st.subheader("Study hours by subject")

st.caption("This plan divides your available study time equally across all subjects.")

for subject_number in range(1, number_of_subjects + 1):
    st.write(f"**Subject {subject_number}** — {hours_per_subject:.1f} hours")
    st.progress(hours_per_subject / total_hours if total_hours else 0)

st.info(
    f"You have {total_hours} study hours over {days_until_exam} days. "
    f"Try to study around {daily_study_hours} hours each day."
)

st.caption("Tip: Give extra time to difficult subjects by adjusting your personal timetable.")
