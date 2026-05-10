import streamlit as st

def render():
    st.markdown("""
    <div style='text-align:center; padding: 3rem 1rem 2rem;'>
        <div style='font-size:4rem; margin-bottom:1rem;'>🤖</div>
        <h1 style='font-size:2.8rem; font-weight:700; margin-bottom:0.5rem;
                   background: linear-gradient(135deg, #667eea, #a78bfa, #f093fb);
                   -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>
            HireBot
        </h1>
        <p style='font-size:1.15rem; color:#a0a0cc; max-width:580px; margin:0 auto 2rem;'>
            AI-powered candidate pre-screening platform that conducts smart,
            role-specific interviews and delivers instant evaluations.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    cards = [
        ("💬", "Smart Interviews", "Role-specific GPT-driven questions tailored to each job profile"),
        ("📊", "Instant Scoring", "Automated evaluation with score, grade, and hiring recommendation"),
        ("📁", "Result Dashboard", "Track all candidates in one place with filterable insights"),
    ]
    for col, (icon, title, desc) in zip([col1, col2, col3], cards):
        with col:
            st.markdown(f"""
            <div style='background:rgba(255,255,255,0.05); border:1px solid rgba(255,255,255,0.1);
                        border-radius:16px; padding:1.5rem; text-align:center; height:160px;
                        transition: all 0.3s;'>
                <div style='font-size:2rem;'>{icon}</div>
                <div style='font-weight:600; color:#fff; margin:0.5rem 0;'>{title}</div>
                <div style='font-size:0.82rem; color:#8888bb;'>{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style='background:rgba(102,126,234,0.1); border:1px solid rgba(102,126,234,0.25);
                border-radius:16px; padding:2rem; margin-top:1rem;'>
        <h3 style='color:#a78bfa; margin-bottom:1rem;'>🚀 How It Works</h3>
        <div style='display:grid; grid-template-columns: repeat(4, 1fr); gap:1rem; text-align:center;'>
    """, unsafe_allow_html=True)

    steps = [
        ("1️⃣", "Enter candidate details & job role"),
        ("2️⃣", "AI conducts a structured interview"),
        ("3️⃣", "GPT evaluates responses automatically"),
        ("4️⃣", "View scores, grades & recommendations"),
    ]
    cols = st.columns(4)
    for col, (num, text) in zip(cols, steps):
        with col:
            st.markdown(f"""
            <div style='text-align:center;'>
                <div style='font-size:1.8rem;'>{num}</div>
                <div style='font-size:0.82rem; color:#b0b0dd; margin-top:0.4rem;'>{text}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("</div></div>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style='text-align:center;'>
        <p style='color:#7777aa; font-size:0.85rem;'>
            👈 Click <strong style='color:#a78bfa;'>Start Interview</strong> in the sidebar to begin
        </p>
    </div>
    """, unsafe_allow_html=True)
