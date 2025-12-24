import streamlit as st

# === Utility Functions ===
# streamlit run cgpa_calculator.py
def get_grade_from_percentage(percent):
    if percent >= 90:
        return 'A+', '🏅'
    elif percent >= 80:
        return 'A', '🌟'
    elif percent >= 70:
        return 'B', '✨'
    elif percent >= 60:
        return 'C', '👍'
    elif percent >= 50:
        return 'D', '😊'
    else:
        return 'F', '💪'

# === Grade Calculator ===
def grade_calculator():
    st.subheader("📊 Grade Calculator")
    col1, col2 = st.columns(2)
    with col1:
        total_marks = st.number_input("Total Marks 📝", min_value=1, value=100)
    with col2:
        obtained_marks = st.number_input("Marks You Got ✍", min_value=0, max_value=total_marks, value=0)
    if st.button("Calculate My Grade 🎯"):
        percent = obtained_marks / total_marks * 100
        grade, emoji = get_grade_from_percentage(percent)
        st.markdown(f"### Results 📊\n- Percentage: {percent:.2f}%\n- Grade: *{grade} {emoji}*")
        if grade in ['A+', 'A']:
            st.balloons()

# === SGPA Calculator ===
def sgpa_calculator():
    st.subheader("🎓 SGPA Calculator")
    num_subj = st.number_input("Number of Subjects 📚", min_value=1, max_value=10, value=5)# streamlit run "cgpa_calculator.py"
    total_credits = 0
    weighted_sum = 0.0
    st.markdown("### Enter Your Grades 📝")
    for i in range(int(num_subj)):
        colA, colB = st.columns(2)
        with colA:
            gp = st.number_input(f"Grade Points Subject {i+1} 📊", min_value=0.0, max_value=10.0, value=0.0, key=f"gp_{i}")
        with colB:
            cr = st.number_input(f"Credits Subject {i+1} 💫", min_value=1, max_value=6, value=3, key=f"cr_{i}")
        weighted_sum += gp * cr
        total_credits += cr
    if st.button("Calculate SGPA 🎯"):
        if total_credits:
            sgpa = weighted_sum / total_credits
            st.success(f"### Your SGPA ✨: {sgpa:.2f} 🎉")
        else:
            st.error("Total credits cannot be zero! 😅")

# === CGPA Calculator ===
def cgpa_calculator():
    st.subheader("🏅 CGPA Calculator")
    sem_count = st.selectbox("Select Number of Semesters 📘", list(range(1, 9)), index=7)
    total_sgpa = 0.0
    st.markdown("### Enter SGPA for Each Semester 🎓")
    for i in range(sem_count):
        sgpa = st.number_input(f"SGPA for Semester {i+1}", min_value=0.0, max_value=10.0, value=0.0, key=f"sem_{i}")
        total_sgpa += sgpa
    if st.button("Calculate CGPA 🎯"):
        if sem_count:
            cgpa = total_sgpa / sem_count
            percentage = (cgpa - 0.75) * 10
            st.success(f"### Your CGPA Across {sem_count} Semesters is: {cgpa:.2f} 🌟")
            st.info(f"🎓 Estimated Percentage: {percentage:.2f}%")
        else:
            st.error("Number of semesters must be at least 1! 😅")

# === Main App ===
def main():
    st.title("🎓 Student Academic Calculator")
    tabs = st.tabs(["Grade Calculator", "SGPA Calculator", "CGPA Calculator"])

    with tabs[0]:
        grade_calculator()
    with tabs[1]:
        sgpa_calculator()
    with tabs[2]:
        cgpa_calculator()

if __name__ == "__main__":
    main()