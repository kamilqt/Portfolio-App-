# 🎨 Camille Rico Ramilo — Graphic Designer Portfolio

A personal portfolio web application built with **Python** and **Streamlit**, created by **Camille Rico Ramilo**.

---

## 👩‍🎨 About This App

This is a multipage portfolio app showcasing the work, skills, and background of a Graphic Designer. It features a **light red background**, **Pacifico script font** for titles, and clean simple layouts across all pages.

---

## 📁 Project Structure

```
portfolio_app/
│
├── Home.py                  ← Root/Landing page (no app.py)
├── camille.png              ← Profile photo
├── .streamlit/
│   └── config.toml          ← Theme configuration
├── pages/
│   ├── 1_🤷‍♀️_About.py
│   ├── 2_✂️_Skills.py
│   ├── 3_📁_Projects.py
│   └── 4_📞_Contact.py
└── README.md
```

> **Note:** `Home.py` serves as the root entry point. There is no `app.py`.

---

## 📄 Pages

| Page | Description |
|------|-------------|
| 🏠 Home | Landing page with name and tagline |
| 🤷‍♀️ About | Profile photo, personal background, education, and goals |
| ✂️ Skills | Skill progress bars for design tools and creative skills |
| 📁 Projects | Expandable project cards with descriptions |
| 📞 Contact | Message form and social media links |

---

## 🎨 Design

- **Background color:** Light red `#ffcccc` (all pages)
- **Title font:** Pacifico (script style) — black
- **Subtitle font:** Lato (sans-serif) — on Home page
- **Profile photo:** `camille.png`

---

## 🚀 How to Run Locally

1. **Install Streamlit:**
   ```bash
   pip install streamlit
   ```

2. **Run the app:**
   ```bash
   cd portfolio_app
   streamlit run Home.py
   ```

3. Open your browser at `http://localhost:8501`

---

## ☁️ How to Deploy on Streamlit Community Cloud

1. Push this entire folder to a **GitHub repository**
2. Make sure `camille.png` is included in the repo
3. Go to [share.streamlit.io](https://share.streamlit.io)
4. Connect your GitHub account and select the repository
5. Set **Main file path** to `Home.py`
6. Click **Deploy!**

---

## 📞 Contact

- **Email:** camilleramilo282@gmail.com
- **Facebook:** [facebook.com/camillejoy.ramilo](https://www.facebook.com/camillejoy.ramilo)
- **GitHub:** [github.com/](https://github.com/)

---

*Activity 02 — Streamlit Multipage App | Graphic Designer Portfolio*