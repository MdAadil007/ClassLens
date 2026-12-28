
import streamlit as st


def login_screen(navigate):

    role = st.session_state.role

    if role not in ["student", "teacher"]:
        navigate("home")

    left, center, right = st.columns([1, 1.7, 1])

    with center:

        if st.button("← Back to Home"):
            navigate("home")

        with st.container(border=True):

            if role == "student":
                st.title("🎓 Student Login")
            else:
                st.title("👨‍🏫 Teacher Login")

            st.caption(
                "Welcome to your ClassLens workspace."
            )

            st.divider()

            st.text_input(
                "Institutional Email",
                placeholder="name@university.edu",
                disabled=True
            )

            st.text_input(
                "Password",
                placeholder="Enter your password",
                type="password",
                disabled=True
            )

            st.checkbox(
                "Remember me",
                disabled=True
            )

            st.info(
                "Authentication will be enabled "
                "in a later development phase."
            )

            if st.button(
                "Preview Dashboard →",
                type="primary",
                use_container_width=True
            ):
                navigate(role)

            st.caption(
                "This is a frontend demonstration."
            )
