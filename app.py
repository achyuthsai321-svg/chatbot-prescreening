import streamlit as st
from pages import home, chatbot, dashboard, about
from utils.session import init_session

st.set_page_config(
    page_title="HireBot - AI Pre-Screening Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject global styles
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700&family=Space+Mono:wght@400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Sora', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    min-height: 100vh;
}

section[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.05);
    border-right: 1px solid rgba(255,255,255,0.1);
    backdrop-filter: blur(10px);
}

section[data-testid="stSidebar"] * {
    color: #e0e0ff !important;
}

.stButton > button {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.5rem 1.5rem;
    font-family: 'Sora', sans-serif;
    font-weight: 600;
    transition: all 0.3s ease;
    width: 100%;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(102,126,234,0.4);
}

.stTextInput > div > input,
.stTextArea > div > textarea,
.stSelectbox > div > div {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    font-family: 'Sora', sans-serif !important;
}

h1, h2, h3 {
    color: #ffffff !important;
    font-family: 'Sora', sans-serif !important;
}

p, li, label {
    color: #c8c8e8 !important;
}

.element-container {
    animation: fadeIn 0.5s ease;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}
</style>
""", unsafe_allow_html=True)

init_session()

# Sidebar Navigation
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0 2rem;'>
        <div style='font-size:2.5rem;'>🤖</div>
        <div style='font-family: Space Mono, monospace; font-size:1.2rem; font-weight:700;
                    background: linear-gradient(135deg, #667eea, #a78bfa);
                    -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>
            HireBot
        </div>
        <div style='font-size:0.72rem; color: #8888aa; margin-top:2px;'>AI Pre-Screening Platform</div>
    </div>
    """, unsafe_allow_html=True)

    nav = st.radio(
        "Navigate",
        ["🏠  Home", "💬  Start Interview", "📊  Dashboard", "ℹ️  About"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    if st.session_state.get("candidate_name"):
        st.markdown(f"""
        <div style='padding:0.8rem; background:rgba(102,126,234,0.15);
                    border-radius:10px; border:1px solid rgba(102,126,234,0.3);'>
            <div style='font-size:0.7rem; color:#8888cc;'>ACTIVE SESSION</div>
            <div style='font-weight:600; color:#fff;'>👤 {st.session_state.candidate_name}</div>
            <div style='font-size:0.75rem; color:#a0a0cc;'>
                Role: {st.session_state.get("job_role","—")}
            </div>
        </div>
        """, unsafe_allow_html=True)

page = nav.split("  ")[1]

if page == "Home":
    home.render()
elif page == "Start Interview":
    chatbot.render()
elif page == "Dashboard":
    dashboard.render()
elif page == "About":
    about.render()
