import streamlit as st

# Load CSS
with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# Header
st.markdown(
    """
    <h1 style='text-align:center; color:white; font-size:60px;'>
        📄 Resume
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='text-align:center; color:#cbd5e1; font-size:20px;'>
        Download my resume to explore my academic journey, technical skills,
        projects, certifications, internships, and professional accomplishments.
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")
st.write("")

# Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='skill-card'>
        <h1>🎓</h1>
        <h3>B.Tech Student</h3>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='skill-card'>
        <h1>💻</h1>
        <h3>3 Projects</h3>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='skill-card'>
        <h1>📜</h1>
        <h3>Certifications</h3>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# Download Button
with open("assets/resume.pdf", "rb") as pdf:
    st.download_button(
        label="⬇ Download Resume",
        data=pdf,
        file_name="Chitturi_Thanu_Sri_Resume.pdf",
        mime="application/pdf",
        use_container_width=True
    )

# Button CSS
st.markdown("""
<style>

.skill-card{
    background:rgba(255,255,255,0.05);
    backdrop-filter:blur(10px);
    border:1px solid rgba(255,255,255,0.1);
    border-radius:20px;
    padding:30px;
    text-align:center;
    color:white;
    min-height:180px;
}

.skill-card:hover{
    transform:translateY(-5px);
    transition:0.3s;
}

.stDownloadButton button{
    width:100%;
    height:60px;

    background:white !important;
    color:black !important;

    font-size:18px !important;
    font-weight:700 !important;

    border:none !important;
    border-radius:15px !important;
}

.stDownloadButton button:hover{
    background:#f3f4f6 !important;
    color:black !important;
}

</style>
""", unsafe_allow_html=True)