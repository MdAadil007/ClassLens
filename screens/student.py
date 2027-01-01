
import streamlit as st


def student_screen(navigate):
    if not st.session_state.get("authenticated"):
        navigate("login", "student")
        return

    if st.session_state.get("auth_role") != "student":
        navigate("login", "student")
        return

    user = st.session_state.user

    # Sidebar
    with st.sidebar:

        st.title("ClassLens")
        st.caption("Student Workspace")

        st.divider()

        menu = st.radio(
            "Navigation",
            [
                "Overview",
                "My Attendance",
                "My Subjects",
                "My Profile"
            ],
            label_visibility="collapsed"
        )

        st.divider()

    if st.button("Logout", use_container_width=True):

        st.session_state.user = None
        st.session_state.authenticated = False
        st.session_state.auth_role = None

        navigate("home")

    st.caption("STUDENT WORKSPACE / " + menu.upper())

    # Sample subject data
    subjects = {
        "Data Structures": 92,
        "DBMS": 85,
        "Mathematics": 78,
        "Machine Learning": 96,
        "Operating Systems": 87
    }

    if menu == "Overview":

        st.title(f"Welcome, {user['name']} 👋")
        st.write(
            "Here is an overview of your academic activity."
        )
        

        