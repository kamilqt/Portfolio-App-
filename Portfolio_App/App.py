import streamlit as st

st.set_page_config(page_title="My Portfolio", page_icon="🎨")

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

st.markdown('<div class="title-script">🎨 Welcome to My Portfolio</div>', unsafe_allow_html=True)
st.write("")
st.markdown('<div class="subtitle-text">Navigate through my portfolio using the sidebar</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle-text">Sections included:</div>', unsafe_allow_html=True)
st.write("- 🏠Home")
st.write("- 🤷‍♀️About Me")
st.write("- ✂️Skills")
st.write("- 📁Projects")
st.write("- 📞Contact")
