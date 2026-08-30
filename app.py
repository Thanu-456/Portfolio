import streamlit as st

# ==========================
# Page Configuration
# ==========================
st.set_page_config(
    page_title="Thanu Sri Portfolio",
    page_icon="🚀",
    layout="wide"
)

# ==========================
# Load Custom CSS
# ==========================
with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ==========================
# HERO SECTION
# ==========================

col1, col2 = st.columns([1, 2])

with col1:
    st.image("assets/profile.jpeg", width=270)

with col2:

    st.markdown("""
    <h1 class="hero-title">
        Hi, I'm Thanu Sri 👋
    </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h3 class="hero-subtitle">
        Full Stack Developer
    </h3>
    """, unsafe_allow_html=True)

    st.write("""
Final-year B.Tech student passionate about Artificial Intelligence,
Machine Learning and Full Stack Development.

I enjoy building innovative solutions that solve real-world problems
through technology and data-driven decision-making.
""")

st.markdown("---")

# ==========================
# INTERNSHIPS
# ==========================

st.markdown("""
<h2 class="section-title">
💼 Internships
</h2>
""", unsafe_allow_html=True)

st.markdown("""
<div class="internship-card">

<h3>📈 AI-Powered Mobile Stock Screener and Advisory Platform</h3>
<p><b>Infosys Springboard</b></p>

<ul>
<li>Designed and developed responsive mobile interfaces for stock screening and portfolio management.</li>
<li>Developed AI-based recommendation modules to generate <b>Buy, Hold, and Sell</b> suggestions.</li>
</ul>

<hr>

<h3>🥗 AI Diet Planner</h3>
<p><b>Edunet Foundation (AICTE) | 6 Weeks</b></p>

<ul>
<li>Developed an AI-based Diet Planner for personalized meal recommendations.</li>
<li>Generated diet plans based on user health goals and preferences.</li>
</ul>

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ==========================
# CAREER OBJECTIVE
# ==========================

st.markdown("""
<h2 class="section-title">
🎯 Career Objective
</h2>
""", unsafe_allow_html=True)

st.write("""
Aspiring Full Stack Developer seeking opportunities to apply
Machine Learning, Data Analytics and Software Development skills
to solve real-world problems and contribute to innovative projects.
""")

st.markdown("---")

# ==========================
# FOOTER
# ==========================

st.markdown("""
<div style="text-align:center;padding:20px;">
<h4>✨ Thank you for visiting my Portfolio ✨</h4>
</div>
""", unsafe_allow_html=True)