
import streamlit as st

from services.auth import login_student, login_teacher


def login_screen(navigate):

    role = st.session_state.get("role")

    if role not in ["student", "teacher"]:
        navigate("home")
        return

    left, center, right = st.columns([1, 1.7, 1])

    with center:

        if st.button("← Back to Home"):
            navigate("home")

        with st.container(border=True):

            if role == "student":
                st.title("🎓 Student Login")

            else:
                st.title("👨‍🏫 Teacher Login")

            st.caption("Welcome back to ClassLens.")

            st.divider()

            with st.form("login_form"):

                username = st.text_input("Username")

                password = st.text_input(
                    "Password",
                    type="password"
                )

                login = st.form_submit_button(
                    "Login →",
                    type="primary",
                    use_container_width=True
                )

            if login:

                if role == "student":

                    success, message, user = login_student(
                        username, password
                    )

                else:

                    success, message, user = login_teacher(
                        username, password
                    )

                if success:

                    st.session_state.user = user
                    st.session_state.authenticated = True
                    st.session_state.auth_role = role

                    navigate(role)

                else:

                    st.error(message)

            st.divider()

            if st.button("Don't have an account? Sign Up"):

                navigate("signup", role)
