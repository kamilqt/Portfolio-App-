import streamlit as st

st.set_page_config(page_title="Projects", page_icon="📁")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Lato:wght@400;700&display=swap');

    .stApp {
        background-color: #ffcccc;
    }

    .title-script {
        font-family: 'Pacifico', cursive;
        color: black;
        font-size: 2.8rem;
    }

    .subtitle-text {
        font-family: 'Lato', sans-serif;
        font-size: 1.1rem;
        color: black;
        margin-top: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="title-script">📁 My Projects</div>', unsafe_allow_html=True)
st.write("")

projects = {
    "Brand Identity Design": "🏷️ Designed logos, color palettes, and brand guidelines for local small businesses.",
    "Social Media Content Pack": "📱 Created a full set of social media graphics, banners, and story templates for a client's online store.",
    "Event Poster Series": "🎉 Designed a series of promotional posters for school and community events.",
    "T-Shirt & Merchandise Design": "👕 Produced print-ready artwork for t-shirts, stickers, and merchandise.",
    "UI Mockup Design": "🖥️ Created wireframes and visual mockups for a mobile app using Figma."
}

for name, desc in projects.items():
    with st.expander(name):
        st.write(desc)