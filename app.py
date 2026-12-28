
import streamlit as st
from pathlib import Path

from screens.home import home_screen
from screens.login import login_screen
from screens.student import student_screen
from screens.teacher import teacher_screen


st.set_page_config(
    page_title="ClassLens",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# Load CSS
css_path = Path(__file__).parent / "assets" / "style.css"

with open(css_path, encoding="utf-8") as file:
    st.markdown(
        f"<style>{file.read()}</style>",
        unsafe_allow_html=True
    )


# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "home"

if "role" not in st.session_state:
    st.session_state.role = None


# Navigation
def navigate(page, role=None):

    st.session_state.page = page

    if role is not None:
        st.session_state.role = role

    st.rerun()


# Common navigation header
st.markdown("""
    <div class="navbar">
        <div class="brand-name">◈ ClassLens</div>
        <div class="brand-subtitle">
            Intelligent Attendance Management
        </div>
    </div>
""", unsafe_allow_html=True)


# Screen routing
page = st.session_state.page

if page == "home":
    home_screen(navigate)

elif page == "login":
    login_screen(navigate)

elif page == "student":
    student_screen(navigate)

elif page == "teacher":
    teacher_screen(navigate)


# Common footer
st.markdown("""
    <div class="custom-footer">
        ClassLens • Academic Management Made Simple
    </div>
""", unsafe_allow_html=True)
