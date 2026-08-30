import streamlit as st

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>",
                unsafe_allow_html=True)

st.markdown("""
<h1 class="section-title">
About Me
</h1>

<div class="glass float">

<h2>Hello 👋</h2>

<p>
I am Chitturi Thanu Sri,
a final-year B.Tech student with a strong interest in
Full Stack Development.

I enjoy building innovative solutions that combine technology and creativity to solve
real-world problems. My experience includes developing AI-powered applications,
data-driven systems, and modern web applications.

I am continuously learning new technologies and seeking opportunities to apply my
skills in challenging and impactful projects.
</p>

</div>
""", unsafe_allow_html=True)