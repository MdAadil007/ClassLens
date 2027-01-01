
import streamlit as st


def teacher_screen(navigate):
    
    if not st.session_state.get("authenticated"):
        navigate("login", "teacher")
        return

    if st.session_state.get("auth_role") != "teacher":
        navigate("login", "teacher")
        return

    user = st.session_state.user
    with st.sidebar:

        st.title("ClassLens")
        st.caption("Teacher Workspace")

        st.divider()

        menu = st.radio(
            "Navigation",
            [
                "Overview",
                "My Classes",
                "Students",
                "Attendance Records"
            ],
            label_visibility="collapsed"
        )

        st.divider()

    if st.button("Logout", use_container_width=True):

        st.session_state.user = None
        st.session_state.authenticated = False
        st.session_state.auth_role = None

        navigate("home")

    st.caption("TEACHER WORKSPACE / " + menu.upper())

    if menu == "Overview":

        st.title(f"Welcome, {user['name']} 👋")
        st.write(
            "Manage your classrooms from a single workspace."
        )

        st.caption("Demonstration data")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Students", "120")
        c2.metric("Active Subjects", "4")
        c3.metric("Today's Classes", "3")
        c4.metric("Average Attendance", "86%")

        st.write("")

        left, right = st.columns([2, 1])

        with left:

            with st.container(border=True):

                st.subheader("Today's Classes")

                classes = [
                    ("Data Structures", "09:00 AM", "60"),
                    ("DBMS", "11:00 AM", "45"),
                    ("Machine Learning", "02:00 PM", "55")
                ]

                for subject, time, students in classes:

                    st.markdown(f"### {subject}")

                    st.caption(
                        f"{time} | {students} enrolled students"
                    )

                    st.divider()

        with right:

            with st.container(border=True):

                st.subheader("Quick Actions")

                st.button(
                    "Mark Attendance",
                    use_container_width=True,
                    disabled=True
                )

                st.button(
                    "Create Lecture Session",
                    use_container_width=True,
                    disabled=True
                )

                st.button(
                    "Generate Report",
                    use_container_width=True,
                    disabled=True
                )

                st.caption(
                    "These features will be implemented "
                    "in upcoming phases."
                )

    elif menu == "My Classes":

        st.title("My Classes")

        for subject in [
            "Data Structures",
            "DBMS",
            "Machine Learning",
            "Operating Systems"
        ]:

            with st.container(border=True):
                st.subheader(subject)
                st.caption("Active subject • Sample")

    elif menu == "Students":

        st.title("Student Directory")

        st.dataframe(
            {
                "Roll Number": ["001", "002", "003"],
                "Student": [
                    "Demo Student 1",
                    "Demo Student 2",
                    "Demo Student 3"
                ],
                "Attendance": ["92%", "85%", "88%"]
            },
            use_container_width=True,
            hide_index=True
        )

    elif menu == "Attendance Records":

        st.title("Attendance Records")

        st.dataframe(
            {
                "Subject": [
                    "Data Structures",
                    "DBMS",
                    "Machine Learning"
                ],
                "Enrolled": [60, 45, 55],
                "Present": [54, 40, 50]
            },
            use_container_width=True,
            hide_index=True
        )

        st.caption("Sample records only")
