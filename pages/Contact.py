import streamlit as st

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>",
                unsafe_allow_html=True)

st.markdown("""
<h1 class="section-title">
Contact Me
</h1>
<p>I'm always open to discussing internship opportunities,
projects, collaborations, and new ideas.
Feel free to reach out!
</p>

<div class="glass">

<h3>📧 thanusrichitturi@gmail.com</h3>

<h3>📱 +91 9573369044</h3>

<br>

<a href="https://www.linkedin.com/in/chitturi-thanu-sri-2454882b3?utm_source=share_via&utm_content=profile&utm_medium=member_android" class="btn">
LinkedIn
</a>

&nbsp;&nbsp;

<a href="https://github.com/Thanu-456" class="btn">
GitHub
</a>

</div>
""", unsafe_allow_html=True)