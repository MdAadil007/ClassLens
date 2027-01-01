
import streamlit as st

from services.auth import register_student


def signup_screen(navigate):

    left, center, right = st.columns([1, 1.7, 1])

    with center:

        if st.button("← Back to Home"):
            navigate("home")

        with st.container(border=True):

            st.title("Create Account")

            st.caption("Join the ClassLens workspace.")

            role = st.radio(
                "Register as",
                ["student", "teacher"],
                horizontal=True,
                index=1 if st.session_state.get("role") == "teacher" else 0
            )

            st.divider()

            if role == "teacher":

                st.info(
                    "Teacher accounts require institutional approval. "
                    "Please contact your administrator."
                )

            else:

                with st.form("signup_form", clear_on_submit=True):

                    name = st.text_input("Full Name")

                    username = st.text_input("Username")

                    password = st.text_input(
                        "Password",
                        type="password"
                    )

                    confirm_password = st.text_input(
                        "Confirm Password",
                        type="password"
                    )

                    signup = st.form_submit_button(
                        "Create Account →",
                        type="primary",
                        use_container_width=True
                    )

                if signup:

                    success, message = register_student(
                        username,
                        name,
                        password,
                        confirm_password
                    )

                    if success:

                        st.success(message)

                    else:

                        st.error(message)

            st.divider()

            if st.button("Already have an account? Login"):

                navigate("login", role)
