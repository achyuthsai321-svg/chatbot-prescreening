import streamlit as st

def render():
    st.markdown("""
    <h2 style='background: linear-gradient(135deg, #667eea, #a78bfa);
               -webkit-background-clip: text; -webkit-text-fill-color: transparent;
               font-size:1.8rem; margin-bottom:0.3rem;'>
        ℹ️ About HireBot
    </h2>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style='background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.1);
                border-radius:16px; padding:2rem; margin-bottom:1.5rem;'>
        <h3 style='color:#a78bfa;'>🎓 Project Overview</h3>
        <p style='color:#c0c0dd; line-height:1.8;'>
            <strong>HireBot</strong> is a Chatbot-Based Candidate Pre-Screening Platform developed
            as a final year academic project. It uses <strong>OpenAI's GPT model</strong> to conduct
            structured pre-screening interviews for various job roles, evaluate candidate responses,
            and provide an automated hiring recommendation — eliminating the need for initial
            manual HR screening.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div style='background:rgba(102,126,234,0.1); border:1px solid rgba(102,126,234,0.2);
                    border-radius:14px; padding:1.5rem;'>
            <h4 style='color:#a78bfa; margin-bottom:1rem;'>🛠️ Tech Stack</h4>
            <ul style='color:#b0b0dd; line-height:2; list-style:none; padding:0;'>
                <li>🐍 <strong>Python 3.10+</strong> — Core language</li>
                <li>🎈 <strong>Streamlit</strong> — Web UI framework</li>
                <li>🤖 <strong>OpenAI GPT-3.5 Turbo</strong> — AI engine</li>
                <li>📦 <strong>openai</strong> — Official Python SDK</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style='background:rgba(167,139,250,0.1); border:1px solid rgba(167,139,250,0.2);
                    border-radius:14px; padding:1.5rem;'>
            <h4 style='color:#a78bfa; margin-bottom:1rem;'>✨ Key Features</h4>
            <ul style='color:#b0b0dd; line-height:2; list-style:none; padding:0;'>
                <li>💬 Role-specific GPT-driven Q&A</li>
                <li>📊 Automated scoring (0–100)</li>
                <li>🏷️ Grade & recommendation engine</li>
                <li>📁 Multi-candidate session dashboard</li>
                <li>🔒 Secure API key handling</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style='background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.1);
                border-radius:16px; padding:1.5rem;'>
        <h4 style='color:#a78bfa;'>📁 Project Structure</h4>
        <pre style='background:rgba(0,0,0,0.3); border-radius:10px; padding:1rem;
                    color:#c0ffa0; font-size:0.82rem; overflow-x:auto;'>
chatbot-prescreening/
├── app.py                  # Main entry point
├── requirements.txt        # Dependencies
├── .gitignore
├── README.md
├── pages/
│   ├── home.py             # Landing page
│   ├── chatbot.py          # Interview chatbot
│   ├── dashboard.py        # Results dashboard
│   └── about.py            # This page
└── utils/
    ├── session.py          # Session management
    └── gpt_engine.py       # OpenAI API integration
        </pre>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align:center; color:#5555aa; font-size:0.82rem;'>
        Built with ❤️ using Streamlit & OpenAI GPT · Final Year Academic Project
    </div>
    """, unsafe_allow_html=True)
