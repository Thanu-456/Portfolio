import streamlit as st

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>",
                unsafe_allow_html=True)

st.markdown(
'<h1 class="section-title">Projects</h1>',
unsafe_allow_html=True
)

projects=[
(
"🌾 Climate Smart Crop Advisory System",
"Developed an AI-powered agricultural advisory platform that combines Machine Learning and real-time weather data to provide crop recommendations and yield predictions. The system helps farmers make informed decisions through climate risk analysis and interactive data visualizations."
),

(
"📈 AI Stock Recommendation System",
"Developed an AI-powered stock recommendation platform that analyzes market trends and financial data to generate Buy, Hold, and Sell recommendations. The system leverages Machine Learning techniques and interactive visualizations to support informed investment decisions and portfolio management."
),

(
"🥗 AI Diet Planner",
"Developed an AI-powered Diet Planner that generates personalized meal recommendations based on user preferences, health goals, and nutritional requirements. The system analyzes dietary data to create balanced meal plans and promote healthier lifestyle choices through intelligent recommendations."
)
]

for title,desc in projects:

    st.markdown(f"""
    <div class="glass project">

    <h2>{title}</h2>

    <p>{desc}</p>

    </div>
    """, unsafe_allow_html=True)