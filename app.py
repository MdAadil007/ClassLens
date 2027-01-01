
import streamlit as st
from pathlib import Path

from screens.home import home_screen
from screens.login import login_screen
from screens.student import student_screen
from screens.teacher import teacher_screen
from screens.signup import signup_screen


# =========================
# PAGE CONFIGURATION
# =========================

st.set_page_config(
    page_title="ClassLens",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================
# LOAD GLOBAL CSS
# =========================

css_path = Path(__file__).parent / "assets" / "style.css"

st.html(css_path)


# =========================
# SESSION STATE
# =========================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "role" not in st.session_state:
    st.session_state.role = None

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "user" not in st.session_state:
    st.session_state.user = None

if "auth_role" not in st.session_state:
    st.session_state.auth_role = None


# =========================
# NAVIGATION FUNCTION
# =========================

def navigate(page, role=None):

    st.session_state.page = page

    if page == "home":
        st.session_state.role = None

    elif role is not None:
        st.session_state.role = role

    st.rerun()


# =========================
# LOGOUT FUNCTION
# =========================

def logout():

    st.session_state.user = None
    st.session_state.authenticated = False
    st.session_state.auth_role = None
    st.session_state.role = None

    navigate("home")


# =========================
# GLOBAL HEADER
# =========================

st.html("""
    <div class="navbar">

        <div class="brand-name">
            <span class="brand-icon">◈</span>
            ClassLens
        </div>

        <div class="brand-subtitle">
            Intelligent Academic Management
        </div>

    </div>
""")


# =========================
# NAVIGATION BUTTONS
# =========================

left, center, right = st.columns([6, 1, 1])

with left:

    if st.button("Home", key="nav_home"):
        navigate("home")


if not st.session_state.authenticated:

    with center:

        if st.button(
            "Login",
            key="nav_login",
            use_container_width=True
        ):
            navigate("select_role")

    with right:

        if st.button(
            "Sign Up",
            key="nav_signup",
            type="primary",
            use_container_width=True
        ):
            navigate("signup", "student")

else:

    with center:

        if st.button(
            "Dashboard",
            key="nav_dashboard",
            use_container_width=True
        ):
            navigate(st.session_state.auth_role)

    with right:

        if st.button(
            "Logout",
            key="nav_logout",
            use_container_width=True
        ):
            logout()


# =========================
# ROLE SELECTION SCREEN
# =========================

def select_role_screen():

    st.title("Choose Your Workspace")

    st.caption(
        "Select your role to continue to login."
    )

    student, teacher = st.columns(2)

    with student:

        with st.container(border=True):

            st.subheader("🎓 Student Portal")

            st.write(
                "View your attendance, subjects "
                "and academic records."
            )

            if st.button(
                "Student Login",
                type="primary",
                use_container_width=True
            ):
                navigate("login", "student")

    with teacher:

        with st.container(border=True):

            st.subheader("👨‍🏫 Teacher Portal")

            st.write(
                "Manage classrooms, students "
                "and attendance records."
            )

            if st.button(
                "Teacher Login",
                type="primary",
                use_container_width=True
            ):
                navigate("login", "teacher")


# =========================
# PAGE ROUTING
# =========================

page = st.session_state.page

if page == "home":

    home_screen(navigate)

elif page == "select_role":

    select_role_screen()

elif page == "login":

    login_screen(navigate)

elif page == "signup":

    signup_screen(navigate)

elif page == "student":

    if (
        st.session_state.authenticated
        and st.session_state.auth_role == "student"
        and st.session_state.user is not None
    ):
        student_screen(navigate)

    else:
        navigate("login", "student")

elif page == "teacher":

    if (
        st.session_state.authenticated
        and st.session_state.auth_role == "teacher"
        and st.session_state.user is not None
    ):
        teacher_screen(navigate)

    else:
        navigate("login", "teacher")

else:

    navigate("home")


# =========================
# GLOBAL FOOTER
# =========================

st.html("""
    <div class="custom-footer">

        © 2026 ClassLens &nbsp; · &nbsp;
        Academic Management, Reimagined.

    </div>
""")
