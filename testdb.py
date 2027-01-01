import streamlit as st
from database.db import supabase

try:
    response = supabase.table("students").select("student_id").execute()

    st.success("Connection successful")
    st.write(response.data)

except Exception as e:
    st.error(str(e))