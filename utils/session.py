import streamlit as st

def init_session():
    defaults = {
        "messages": [],
        "candidate_name": "",
        "job_role": "",
        "interview_started": False,
        "interview_complete": False,
        "score": None,
        "feedback": "",
        "question_count": 0,
        "all_results": [],
        "openai_key_set": False,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

def reset_interview():
    keys = ["messages", "interview_started", "interview_complete",
            "score", "feedback", "question_count"]
    for key in keys:
        if key == "messages":
            st.session_state[key] = []
        elif key == "question_count":
            st.session_state[key] = 0
        else:
            st.session_state[key] = False if "started" in key or "complete" in key else None
    st.session_state["feedback"] = ""
