import streamlit as st

st.set_page_config(page_title="Home", page_icon="🏠")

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

st.markdown('<div class="title-script">🏠 Home</div>', unsafe_allow_html=True)
st.write("")
st.markdown('<div class="subtitle-text"><strong>Hi, I\'m Camille 👋</strong></div>', unsafe_allow_html=True)
st.write("")
st.markdown('<div class="subtitle-text">Graphic Designer | Visual Artist | Creative Thinker</div>', unsafe_allow_html=True)
st.write("")
st.image("camille.png", width=600, caption="Camille Rico Ramilo")
st.info("Welcome to my portfolio! Explore my work and skills.")