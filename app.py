
import streamlit as st
from pathlib import Path

from screens.home import home_screen
from screens.login import login_screen
from screens.student import student_screen
from screens.teacher import teacher_screen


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
# PAGE ROUTING
# =========================

page = st.session_state.page

if page == "home":

    home_screen(navigate)

elif page == "login":

    login_screen(navigate)

elif page == "student":

    student_screen(navigate)

elif page == "teacher":

    teacher_screen(navigate)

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
