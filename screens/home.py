
import streamlit as st


def home_screen(navigate):

    # =========================
    # HERO SECTION
    # =========================

    st.html("""
        <div class="hero">

            <div class="hero-content">

                <div class="hero-tag">
                    YOUR SMART CAMPUS WORKSPACE
                </div>

                <h1>
                    Attendance simplified.<br>
                    <span class="accent">
                        Education amplified.
                    </span>
                </h1>

                <p>
                    One intelligent platform connecting
                    educators, students and classrooms.
                    Experience a smarter approach to
                    academic management.
                </p>

                <div class="hero-features">
                    <span>✓ Unified Workspace</span>
                    <span>✓ Attendance Insights</span>
                    <span>✓ Easy Access</span>
                </div>

            </div>

            <div class="hero-visual">

                <div class="visual-window">

                    <div class="visual-title">
                        Attendance Overview · Demo
                    </div>

                    <div class="visual-row">
                        Data Structures
                        <span class="visual-check">✓</span>
                    </div>

                    <div class="visual-row">
                        Mathematics
                        <span class="visual-check">✓</span>
                    </div>

                    <div class="visual-row">
                        Machine Learning
                        <span class="visual-check">✓</span>
                    </div>

                    <div class="visual-row">
                        DBMS
                        <span class="visual-check">✓</span>
                    </div>

                </div>

            </div>

        </div>
    """)


    # =========================
    # PORTAL SECTION HEADING
    # =========================

    st.html("""
        <div class="section-heading">

            <h2>Choose your workspace</h2>

            <p>
                Select your role to continue
                to your academic portal.
            </p>

        </div>
    """)


    student, teacher = st.columns(2, gap="medium")


    # =========================
    # STUDENT PORTAL
    # =========================

    with student:

        st.html("""
            <div class="portal-card student-card">

                <div class="portal-card-header">

                    <div class="portal-icon student-icon">
                        🎓
                    </div>

                    <div class="role-label">
                        FOR STUDENTS
                    </div>

                </div>

                <h2>Student Portal</h2>

                <p>
                    Your academic journey, organized.
                    Access everything you need in one place.
                </p>

                <div class="portal-feature">
                    <span class="student-check">✓</span>
                    Track your attendance
                </div>

                <div class="portal-feature">
                    <span class="student-check">✓</span>
                    View subjects and timetable
                </div>

                <div class="portal-feature">
                    <span class="student-check">✓</span>
                    Access academic records
                </div>

            </div>
        """)

        if st.button(
            "Enter Student Portal →",
            key="student_portal",
            type="primary",
            use_container_width=True
        ):
            navigate("login", "student")


    # =========================
    # TEACHER PORTAL
    # =========================

    with teacher:

        st.html("""
            <div class="portal-card teacher-card">

                <div class="portal-card-header">

                    <div class="portal-icon teacher-icon">
                        👨‍🏫
                    </div>

                    <div class="role-label">
                        FOR EDUCATORS
                    </div>

                </div>

                <h2>Teacher Portal</h2>

                <p>
                    Manage classrooms with confidence
                    through your dedicated workspace.
                </p>

                <div class="portal-feature">
                    <span class="teacher-check">✓</span>
                    Manage classrooms and subjects
                </div>

                <div class="portal-feature">
                    <span class="teacher-check">✓</span>
                    Monitor student attendance
                </div>

                <div class="portal-feature">
                    <span class="teacher-check">✓</span>
                    Access attendance records
                </div>

            </div>
        """)

        if st.button(
            "Enter Teacher Portal →",
            key="teacher_portal",
            type="primary",
            use_container_width=True
        ):
            navigate("login", "teacher")


    # =========================
    # PLATFORM FEATURES
    # =========================

    c1, c2, c3 = st.columns(3, gap="medium")

    with c1:

        st.html("""
            <div class="feature-box">
                <div class="feature-icon">📊</div>
                <h4>Smart Analytics</h4>
                <p>Understand attendance patterns</p>
            </div>
        """)

    with c2:

        st.html("""
            <div class="feature-box">
                <div class="feature-icon">📚</div>
                <h4>Unified Dashboard</h4>
                <p>Everything in one workspace</p>
            </div>
        """)

    with c3:

        st.html("""
            <div class="feature-box">
                <div class="feature-icon">🛡️</div>
                <h4>Privacy by Design</h4>
                <p>Privacy-focused platform goals</p>
            </div>
        """)

    st.caption(
        "ClassLens frontend preview. "
        "Live attendance and authentication are not enabled."
    )
