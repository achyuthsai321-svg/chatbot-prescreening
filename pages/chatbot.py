import streamlit as st
from utils.gpt_engine import chat_with_gpt, evaluate_candidate
from utils.session import reset_interview
import datetime

JOB_ROLES = [
    "Software Engineer",
    "Data Analyst",
    "HR Executive",
    "Marketing Executive",
    "BPO / Customer Support",
    "Business Analyst",
    "UI/UX Designer",
    "Sales Executive",
]

MAX_QUESTIONS = 7

def render():
    st.markdown("""
    <h2 style='background: linear-gradient(135deg, #667eea, #a78bfa);
               -webkit-background-clip: text; -webkit-text-fill-color: transparent;
               font-size:1.8rem; margin-bottom:0.3rem;'>
        💬 AI Pre-Screening Interview
    </h2>
    <p style='color:#8888bb; font-size:0.88rem; margin-bottom:1.5rem;'>
        Powered by OpenAI GPT • {MAX_QUESTIONS} structured questions per session
    </p>
    """.replace("{MAX_QUESTIONS}", str(MAX_QUESTIONS)), unsafe_allow_html=True)

    # API Key setup
    with st.expander("🔑 OpenAI API Key", expanded=not st.session_state.openai_key_set):
        api_key_input = st.text_input(
            "Enter your OpenAI API Key",
            type="password",
            placeholder="sk-...",
            help="Your key is never stored. Get one at platform.openai.com"
        )
        if st.button("Save Key"):
            if api_key_input.startswith("sk-"):
                st.session_state["api_key"] = api_key_input
                st.session_state["openai_key_set"] = True
                st.success("✅ API Key saved for this session!")
            else:
                st.error("Invalid key format. Should start with 'sk-'")

    if not st.session_state.get("openai_key_set"):
        st.info("👆 Please enter your OpenAI API key to begin.")
        return

    # Setup form
    if not st.session_state.interview_started:
        st.markdown("### 📋 Candidate Details")

        with st.container():
            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("Candidate Full Name", placeholder="e.g. Priya Sharma")
            with col2:
                role = st.selectbox("Applying For", JOB_ROLES)

            experience = st.selectbox(
                "Years of Experience",
                ["Fresher (0 years)", "1-2 years", "3-5 years", "5-10 years", "10+ years"]
            )

            if st.button("🚀 Start Interview"):
                if not name.strip():
                    st.warning("Please enter candidate name.")
                    return
                st.session_state.candidate_name = name.strip()
                st.session_state.job_role = role
                st.session_state.experience = experience
                st.session_state.interview_started = True
                st.session_state.messages = []
                st.session_state.question_count = 0

                # Get opening message from GPT
                opening = chat_with_gpt(
                    [{"role": "user",
                      "content": f"Hello, I am {name}, applying for {role} with {experience} experience."}],
                    st.session_state.api_key,
                    role
                )
                st.session_state.messages.append(
                    {"role": "user",
                     "content": f"Hello, I am {name}, applying for {role} with {experience} experience."}
                )
                st.session_state.messages.append({"role": "assistant", "content": opening})
                st.session_state.question_count += 1
                st.rerun()
        return

    # Active interview
    st.markdown(f"""
    <div style='display:flex; gap:1rem; margin-bottom:1.2rem; flex-wrap:wrap;'>
        <div style='background:rgba(102,126,234,0.15); border:1px solid rgba(102,126,234,0.3);
                    border-radius:8px; padding:0.4rem 0.9rem; font-size:0.8rem; color:#a0a0ff;'>
            👤 {st.session_state.candidate_name}
        </div>
        <div style='background:rgba(167,139,250,0.15); border:1px solid rgba(167,139,250,0.3);
                    border-radius:8px; padding:0.4rem 0.9rem; font-size:0.8rem; color:#c4b5fd;'>
            💼 {st.session_state.job_role}
        </div>
        <div style='background:rgba(240,147,251,0.1); border:1px solid rgba(240,147,251,0.3);
                    border-radius:8px; padding:0.4rem 0.9rem; font-size:0.8rem; color:#f0c3fa;'>
            ❓ Q {st.session_state.question_count}/{MAX_QUESTIONS}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Chat history
    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.messages:
            if msg["role"] == "assistant":
                st.markdown(f"""
                <div style='display:flex; gap:0.8rem; margin-bottom:1rem; align-items:flex-start;'>
                    <div style='background:linear-gradient(135deg,#667eea,#764ba2);
                                width:32px; height:32px; border-radius:50%;
                                display:flex; align-items:center; justify-content:center;
                                font-size:1rem; flex-shrink:0; margin-top:2px;'>🤖</div>
                    <div style='background:rgba(102,126,234,0.12); border:1px solid rgba(102,126,234,0.2);
                                border-radius:0 12px 12px 12px; padding:0.8rem 1rem;
                                color:#e0e0ff; font-size:0.9rem; max-width:85%; line-height:1.6;'>
                        {msg["content"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                if msg["content"].startswith("Hello, I am"):
                    continue
                st.markdown(f"""
                <div style='display:flex; gap:0.8rem; margin-bottom:1rem;
                            align-items:flex-start; flex-direction:row-reverse;'>
                    <div style='background:linear-gradient(135deg,#f093fb,#f5576c);
                                width:32px; height:32px; border-radius:50%;
                                display:flex; align-items:center; justify-content:center;
                                font-size:1rem; flex-shrink:0; margin-top:2px;'>👤</div>
                    <div style='background:rgba(240,147,251,0.1); border:1px solid rgba(240,147,251,0.2);
                                border-radius:12px 0 12px 12px; padding:0.8rem 1rem;
                                color:#f0d0ff; font-size:0.9rem; max-width:85%; line-height:1.6;'>
                        {msg["content"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)

    # Show results if complete
    if st.session_state.interview_complete:
        st.markdown("---")
        st.markdown("### 📊 Interview Evaluation")

        if st.session_state.score is None:
            with st.spinner("🔍 Evaluating responses with AI..."):
                result = evaluate_candidate(
                    st.session_state.messages,
                    st.session_state.api_key,
                    st.session_state.job_role,
                    st.session_state.candidate_name
                )
            if "error" not in result:
                st.session_state.score = result
                result["timestamp"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
                if "all_results" not in st.session_state:
                    st.session_state.all_results = []
                st.session_state.all_results.append(result)
                st.rerun()
            else:
                st.error(f"Evaluation failed: {result['error']}")
                return

        r = st.session_state.score
        score_val = r.get("score", 0)
        grade = r.get("grade", "N/A")
        rec = r.get("recommendation", "N/A")

        rec_color = {"Shortlist": "#22c55e", "Maybe": "#f59e0b", "Reject": "#ef4444"}.get(rec, "#888")
        grade_color = {"A": "#22c55e", "B": "#3b82f6", "C": "#f59e0b",
                       "D": "#f97316", "F": "#ef4444"}.get(grade[0] if grade else "N", "#888")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
            <div style='background:rgba(255,255,255,0.05); border-radius:12px;
                        padding:1.2rem; text-align:center;'>
                <div style='font-size:2.5rem; font-weight:700; color:#a78bfa;'>{score_val}</div>
                <div style='color:#7777aa; font-size:0.8rem;'>SCORE / 100</div>
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div style='background:rgba(255,255,255,0.05); border-radius:12px;
                        padding:1.2rem; text-align:center;'>
                <div style='font-size:2.5rem; font-weight:700; color:{grade_color};'>{grade}</div>
                <div style='color:#7777aa; font-size:0.8rem;'>GRADE</div>
            </div>""", unsafe_allow_html=True)
        with col3:
            st.markdown(f"""
            <div style='background:rgba(255,255,255,0.05); border-radius:12px;
                        padding:1.2rem; text-align:center;'>
                <div style='font-size:1.3rem; font-weight:700; color:{rec_color};
                            margin-top:0.4rem;'>{rec}</div>
                <div style='color:#7777aa; font-size:0.8rem; margin-top:0.2rem;'>RECOMMENDATION</div>
            </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("**✅ Strengths**")
            for s in r.get("strengths", []):
                st.markdown(f"- {s}")
        with col_b:
            st.markdown("**⚠️ Areas to Improve**")
            for w in r.get("weaknesses", []):
                st.markdown(f"- {w}")

        if r.get("summary"):
            st.info(f"📝 **Summary:** {r['summary']}")

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔄 Start New Interview"):
            reset_interview()
            st.session_state.candidate_name = ""
            st.session_state.job_role = ""
            st.rerun()
        return

    # User input
    user_input = st.chat_input("Type your response here...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})

        if user_input.strip().upper() == "DONE" or st.session_state.question_count >= MAX_QUESTIONS:
            st.session_state.interview_complete = True
            st.rerun()
            return

        with st.spinner("HireBot is thinking..."):
            bot_reply = chat_with_gpt(
                st.session_state.messages,
                st.session_state.api_key,
                st.session_state.job_role
            )

        st.session_state.messages.append({"role": "assistant", "content": bot_reply})

        if "DONE" in bot_reply.upper() or st.session_state.question_count >= MAX_QUESTIONS - 1:
            st.session_state.interview_complete = True
        else:
            st.session_state.question_count += 1

        st.rerun()
