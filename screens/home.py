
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



def technology_section():

    st.html("""
        <div class="landing-heading">

            <div class="eyebrow">
                NEXT-GENERATION TECHNOLOGY
            </div>

            <h2>
                Intelligent Attendance, Powered by AI
            </h2>

            <p>
                Discover the technologies planned for
                a smarter classroom experience.
            </p>

        </div>
    """)

    face, voice = st.columns(2, gap="large")


    # Face Recognition Card

    with face:

        st.html("""
            <div class="tech-card">

                <div class="tech-visual face-visual"
                     aria-hidden="true">

                    <div class="face-device">

                        <div class="face-screen">

                            <svg viewBox="0 0 100 120"
                                 width="110"
                                 height="145">

                                <ellipse
                                    cx="50" cy="43"
                                    rx="26" ry="32"
                                    fill="#A5B4FC"
                                />

                                <path
                                    d="M8 120 Q8 78 50 78
                                       Q92 78 92 120"
                                    fill="#818CF8"
                                />

                                <circle cx="40" cy="40"
                                        r="3" fill="#28395B"/>

                                <circle cx="60" cy="40"
                                        r="3" fill="#28395B"/>

                                <path d="M40 60 Q50 68 60 60"
                                      stroke="#28395B"
                                      stroke-width="2"
                                      fill="none"/>

                            </svg>

                            <div class="scan-frame"></div>
                            <div class="scan-line"></div>

                        </div>

                    </div>

                </div>

                <div class="tech-content">

                    <div class="tech-tag">
                        COMPUTER VISION · PLANNED
                    </div>

                    <h3>Face Recognition System</h3>

                    <p>
                        Explore a contactless, camera-based
                        attendance experience designed for
                        classroom environments, with
                        consent and teacher verification.
                    </p>

                    <div class="tech-list">

                        <div>
                            <span>✓</span>
                            Contactless attendance concept
                        </div>

                        <div>
                            <span>✓</span>
                            Teacher verification and review
                        </div>

                        <div>
                            <span>✓</span>
                            Manual attendance alternative
                        </div>

                    </div>

                </div>

            </div>
        """)


    # Voice Recognition Card

    with voice:

        st.html("""
            <div class="tech-card">

                <div class="tech-visual voice-visual"
                     aria-hidden="true">

                    <div class="wave-group">
                        <span></span>
                        <span></span>
                        <span></span>
                        <span></span>
                        <span></span>
                    </div>

                    <div class="voice-circle">

                        <svg viewBox="0 0 24 24"
                             fill="none"
                             stroke="currentColor"
                             stroke-width="1.8"
                             stroke-linecap="round">

                            <rect x="9" y="2"
                                  width="6" height="13"
                                  rx="3"/>

                            <path d="M5 10v2a7 7 0 0 0
                                     14 0v-2"/>

                            <path d="M12 19v3 M8 22h8"/>

                        </svg>

                    </div>

                    <div class="wave-group">
                        <span></span>
                        <span></span>
                        <span></span>
                        <span></span>
                        <span></span>
                    </div>

                </div>

                <div class="tech-content">

                    <div class="tech-tag voice-tag">
                        AUDIO INTELLIGENCE · PLANNED
                    </div>

                    <h3>Voice Recognition System</h3>

                    <p>
                        A proposed voice-based interaction
                        system for classroom attendance,
                        designed to complement existing
                        check-in methods.
                    </p>

                    <div class="tech-list">

                        <div>
                            <span>✓</span>
                            Voice-based interaction
                        </div>

                        <div>
                            <span>✓</span>
                            Consent-based participation
                        </div>

                        <div>
                            <span>✓</span>
                            Alternative check-in methods
                        </div>

                    </div>

                </div>

            </div>
        """)


def workflow_section():

    st.html("""
        <div class="landing-heading">

            <div class="eyebrow">
                SIMPLE. SMART. CONNECTED.
            </div>

            <h2>How ClassLens Works</h2>

            <p>
                A seamless workflow from classroom
                sessions to meaningful attendance insights.
            </p>

        </div>
    """)


    steps = [

        {
            "number": "01",
            "title": "Create Session",
            "description": (
                "Teachers create a lecture session "
                "by selecting their subject, classroom "
                "and scheduled lecture."
            ),
            "icon": """
                <rect x="3" y="4" width="18"
                      height="17" rx="2"/>
                <path d="M16 2v4 M8 2v4 M3 10h18
                         M12 13v5 M9.5 15.5h5"/>
            """
        },

        {
            "number": "02",
            "title": "Record Attendance",
            "description": (
                "Students mark their attendance using "
                "an available check-in method, with "
                "AI-assisted options planned for later."
            ),
            "icon": """
                <path d="M8 3H3v5 M16 3h5v5
                         M3 16v5h5 M21 16v5h-5"/>
                <circle cx="12" cy="10" r="3"/>
                <path d="M7 18q0-5 5-5t5 5"/>
            """
        },

        {
            "number": "03",
            "title": "Review Records",
            "description": (
                "Teachers review attendance entries, "
                "correct discrepancies and confirm "
                "the final classroom records."
            ),
            "icon": """
                <rect x="5" y="4" width="14"
                      height="18" rx="2"/>
                <rect x="9" y="2" width="6"
                      height="4" rx="1"/>
                <path d="M9 14l2 2 5-5"/>
            """
        },

        {
            "number": "04",
            "title": "Attendance Analytics",
            "description": (
                "Students and teachers access "
                "subject-wise attendance, academic "
                "reports and classroom insights."
            ),
            "icon": """
                <path d="M3 3v18h18
                         M7 16v-5
                         M12 16V7
                         M17 16V4"/>
            """
        }

    ]


    columns = st.columns(4, gap="medium")


    for column, step in zip(columns, steps):

        with column:

            st.html(f"""
                <div class="workflow-card">

                    <div class="workflow-icon">

                        <svg viewBox="0 0 24 24"
                             fill="none"
                             stroke="currentColor"
                             stroke-width="1.7"
                             stroke-linecap="round"
                             stroke-linejoin="round"
                             aria-hidden="true">

                            {step['icon']}

                        </svg>

                    </div>

                    <div class="step-number">
                        STEP {step['number']}
                    </div>

                    <h3>{step['title']}</h3>

                    <p>{step['description']}</p>

                </div>
            """)


    # Bottom banner

    st.html("""
        <div class="bottom-banner">

            <h2>
                The Future of Classroom Attendance
            </h2>

            <p>
                Less paperwork. Better insights.
                More time for education.
            </p>

        </div>
    """)
