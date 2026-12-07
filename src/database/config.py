import streamlit as st
<<<<<<< HEAD
=======

>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
from supabase import create_client, Client

supabase: Client = create_client(
    st.secrets["SUPABASE_URL"],
    st.secrets["SUPABASE_KEY"]
)
