import streamlit as st

st.set_page_config(page_title="Skills", page_icon="✂️")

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

st.markdown('<div class="title-script">✂️ Skills</div>', unsafe_allow_html=True)
st.write("")

st.subheader("🎨 Design")
st.write("Canva")
st.progress(95)
st.write("Adobe Photoshop")
st.progress(85)
st.write("Adobe Illustrator")
st.progress(80)
st.write("Figma")
st.progress(75)

st.subheader("🖌️ Creative")
st.write("Logo & Brand Identity")
st.progress(88)
st.write("Social Media Graphics")
st.progress(90)
st.write("Poster & Layout Design")
st.progress(85)
st.write("Typography")
st.progress(80)

st.subheader("🧰 Tools")
st.write("- Canva")
st.write("- Adobe Photoshop")
st.write("- Adobe Illustrator")
st.write("- Figma")
st.write("- Google Slides")