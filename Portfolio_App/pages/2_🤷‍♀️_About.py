import streamlit as st

st.set_page_config(page_title="About", page_icon="🤷‍♀️")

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

st.markdown('<div class="title-script">🤷‍♀️ About Me</div>', unsafe_allow_html=True)
st.write("")

st.image("camille.png", width=200, caption="Camille Rico Ramilo")
st.write("")

st.markdown('<div class="subtitle-text">I am a passionate Graphic Designer who loves turning ideas into visuals.<br>I specialize in creating meaningful designs that communicate, inspire, and leave a lasting impression.</div>', unsafe_allow_html=True)
st.write("")

st.subheader("🎓 Education")
st.write("- BS in Computer Science")
st.write("- Trainings in Graphic Design & Visual Communication")
st.write("- Courses in Typography, Layout, and Branding")

st.subheader("🎯 Goals")
st.write("- Build a strong design portfolio for local and international clients")
st.write("- Become a professional Brand Identity Designer")
st.write("- Combine design and technology to create impactful digital experiences")