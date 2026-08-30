import streamlit as st

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>",
                unsafe_allow_html=True)

st.markdown(
'<h1 class="section-title">Skills</h1>',
unsafe_allow_html=True
)

col1,col2,col3=st.columns(3)

skills=[
"Python",
"HTML",
"CSS",
"JavaScript",
"React",
"SQL"
]

for i,skill in enumerate(skills):

    cols=[col1,col2,col3]

    with cols[i%3]:

        st.markdown(f"""
        <div class="glass skill">

        <h2>⚡</h2>

        <h3>{skill}</h3>

        </div>
        """, unsafe_allow_html=True)