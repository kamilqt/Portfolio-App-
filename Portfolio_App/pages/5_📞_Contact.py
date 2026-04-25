import streamlit as st

st.set_page_config(page_title="Contact", page_icon="📞")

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

st.markdown('<div class="title-script">📞 Contact Me</div>', unsafe_allow_html=True)
st.write("")
st.markdown('<div class="subtitle-text">Interested in working together? Send me a message!</div>', unsafe_allow_html=True)
st.write("")

name = st.text_input("Name", placeholder="Camille Rico Ramilo")
email = st.text_input("Email", placeholder="camilleramilo282@gmail.com")
message = st.text_area("Message", placeholder="Contact me for collaborations, freelance work, or just to say hi!")

if st.button("Send"):
    if name and email and message:
        st.success("Message sent successfully! ✅")
    else:
        st.error("Please fill all fields.")

st.markdown("### Social Links")
st.write("- GitHub: https://github.com/")
st.write("- Facebook: https://www.facebook.com/camillejoy.ramilo")