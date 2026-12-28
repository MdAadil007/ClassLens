
import streamlit as st


def home_screen(navigate):

    st.markdown("""
        <div class="hero">
            <div class="hero-tag">
                THE FUTURE OF CLASSROOMS
            </div>

            <h1>
                Smarter Attendance.<br>
                <span class="accent">
                    Better Classrooms.
                </span>
            </h1>

            <p>
                A unified digital attendance workspace
                designed for students and educators.
                Simplify classroom management with ClassLens.
            </p>
        </div>
    """, unsafe_allow_html=True)

    left, student, teacher, right = st.columns(
        [0.4, 2, 2, 0.4],
        gap="large"
    )

    # Student portal
    with student:

        st.markdown("""
            <div class="portal-card">
                <div class="portal-icon">🎓</div>

                <h2>Student Portal</h2>

                <p>
                    Track your attendance, explore your
                    subjects and access your academic
                    records in one place.
                </p>
            </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Enter Student Portal →",
            key="student_portal",
            type="primary",
            use_container_width=True
        ):
            navigate("login", "student")

    # Teacher portal
    with teacher:

        st.markdown("""
            <div class="portal-card">
                <div class="portal-icon">👨‍🏫</div>

                <h2>Teacher Portal</h2>

                <p>
                    Manage your classrooms, organize
                    student records and monitor
                    attendance efficiently.
                </p>
            </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Enter Teacher Portal →",
            key="teacher_portal",
            type="primary",
            use_container_width=True
        ):
            navigate("login", "teacher")

    st.write("")
    st.write("")

    st.divider()

    st.subheader("Everything your classroom needs")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("### 📊 Attendance Insights")
        st.write(
            "Understand attendance trends with "
            "organized reports and analytics."
        )

    with c2:
        st.markdown("### 📚 Classroom Management")
        st.write(
            "Manage subjects, students and "
            "lecture sessions."
        )

    with c3:
        st.markdown("### 🔒 Secure Workspace")
        st.write(
            "Separate workspaces designed for "
            "students and educators."
        )

    st.caption("Features shown are part of the planned platform.")
