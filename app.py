import os
import streamlit as st

NAME = "Mansi"
PHONE = "8920778970"
EMAIL = "mansi3sept1999@gmail.com"

st.set_page_config(page_title=NAME, layout="centered")

if os.path.exists("PHOTO.jpg"):
    st.image("PHOTO.jpg", width=180)

st.markdown(f"""
<div style="background:linear-gradient(90deg,#7B2CBF,#E0479E);padding:30px;border-radius:16px;text-align:center;">
<h1 style="color:white;margin:0;">Hi, I am {NAME}</h1>
<p style="color:white;font-size:20px;margin:0;">Data Analyst | MIS Executive</p>
</div>
""", unsafe_allow_html=True)

if os.path.exists("resume2_website.pdf"):
    with open("resume2_website.pdf", "rb") as f:
        st.download_button("Download Resume", f, "Mansi_Resume.pdf")

st.header("About Me")
st.write("I have experience in data entry, expense record keeping and career counselling. I use Python and Jupyter Notebook and create dashboards. I am looking for a Data Analyst or MIS Executive role.")

st.header("Experience")
with st.container(border=True):
    st.subheader("Technical Counsellor")
    st.write("- Guided mechanical engineers on career options\n- Handled data entry work")
with st.container(border=True):
    st.subheader("Backend Executive")
    st.write("- Worked in backend operations\n- Maintained records of company expenses")

st.header("Skills")
col1, col2 = st.columns(2)
col1.write("- Python\n- Jupyter Notebook\n- Anaconda\n- Data Analysis")
col2.write("- Data Visualization\n- Dashboards\n- MS Office\n- Data Entry")

st.header("Education")
st.write("- M.A. Political Science (2023)\n- B.A. Programme (2020)\n- Class XII (2017)\n- Class X (2015)")

st.header("Projects")
st.info("Projects coming soon.")

st.header("Contact")
st.write(f"Phone: {PHONE}")
st.write(f"Email: {EMAIL}")
