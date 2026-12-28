
import streamlit as st


def student_screen(navigate):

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

        if st.button(
            "Exit Portal",
            use_container_width=True
        ):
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

        st.title("Welcome, Student 👋")
        st.write(
            "Here is an overview of your academic activity."
        )

        st.caption("Demonstration data")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Overall Attendance", "87.5%")
        c2.metric("Total Subjects", "5")
        c3.metric("Classes Attended", "70")
        c4.metric("Total Classes", "80")

        st.write("")

        left, right = st.columns([2, 1])

        with left:

            with st.container(border=True):

                st.subheader("Subject-wise Attendance")

                for subject, percentage in subjects.items():

                    st.write(f"{subject} — {percentage}%")
                    st.progress(percentage / 100)

        with right:

            with st.container(border=True):

                st.subheader("Today's Schedule")

                st.markdown("**09:00 AM — Data Structures**")
                st.caption("Room 204")

                st.divider()

                st.markdown("**11:00 AM — DBMS**")
                st.caption("Room 108")

                st.divider()

                st.markdown("**02:00 PM — Mathematics**")
                st.caption("Room 302")

    elif menu == "My Attendance":

        st.title("My Attendance")
        st.caption("Sample attendance records")

        records = {
            "Subject": list(subjects.keys()),
            "Attendance (%)": list(subjects.values())
        }

        st.dataframe(
            records,
            use_container_width=True,
            hide_index=True
        )

    elif menu == "My Subjects":

        st.title("My Subjects")

        for subject in subjects:

            with st.container(border=True):
                st.subheader(subject)
                st.caption("Semester subject • Sample")

    elif menu == "My Profile":

        st.title("My Profile")

        with st.container(border=True):

            st.markdown("### Demo Student")
            st.write("Roll Number: DEMO001")
            st.write("Course: Computer Science")
            st.write("Semester: 3")

            st.caption(
                "Real profile data will be connected "
                "through Supabase later."
            )
