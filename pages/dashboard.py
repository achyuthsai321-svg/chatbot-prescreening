import streamlit as st

def render():
    st.markdown("""
    <h2 style='background: linear-gradient(135deg, #667eea, #a78bfa);
               -webkit-background-clip: text; -webkit-text-fill-color: transparent;
               font-size:1.8rem; margin-bottom:0.3rem;'>
        📊 Hiring Dashboard
    </h2>
    <p style='color:#8888bb; font-size:0.88rem; margin-bottom:1.5rem;'>
        All candidate evaluation results from this session
    </p>
    """, unsafe_allow_html=True)

    results = st.session_state.get("all_results", [])

    if not results:
        st.markdown("""
        <div style='text-align:center; padding:4rem; background:rgba(255,255,255,0.03);
                    border:1px dashed rgba(255,255,255,0.1); border-radius:16px;'>
            <div style='font-size:3rem;'>📭</div>
            <div style='color:#6666aa; margin-top:1rem;'>No interviews completed yet.</div>
            <div style='color:#4444aa; font-size:0.82rem; margin-top:0.4rem;'>
                Start an interview to see results here.
            </div>
        </div>
        """, unsafe_allow_html=True)
        return

    # Summary stats
    total = len(results)
    shortlisted = sum(1 for r in results if r.get("recommendation") == "Shortlist")
    avg_score = sum(r.get("score", 0) for r in results) // total if total else 0

    c1, c2, c3 = st.columns(3)
    metrics = [
        ("👥", str(total), "Total Interviewed"),
        ("✅", str(shortlisted), "Shortlisted"),
        ("📈", f"{avg_score}/100", "Avg Score"),
    ]
    for col, (icon, val, label) in zip([c1, c2, c3], metrics):
        with col:
            st.markdown(f"""
            <div style='background:rgba(255,255,255,0.05); border:1px solid rgba(255,255,255,0.1);
                        border-radius:14px; padding:1.4rem; text-align:center;'>
                <div style='font-size:1.8rem;'>{icon}</div>
                <div style='font-size:2rem; font-weight:700; color:#a78bfa;'>{val}</div>
                <div style='font-size:0.78rem; color:#6666aa;'>{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Filter
    roles_available = list(set(r.get("job_role", "") for r in results))
    filter_role = st.selectbox("Filter by Role", ["All"] + roles_available)
    filter_rec = st.selectbox("Filter by Recommendation", ["All", "Shortlist", "Maybe", "Reject"])

    filtered = results
    if filter_role != "All":
        filtered = [r for r in filtered if r.get("job_role") == filter_role]
    if filter_rec != "All":
        filtered = [r for r in filtered if r.get("recommendation") == filter_rec]

    st.markdown(f"**{len(filtered)} candidate(s) found**")
    st.markdown("<br>", unsafe_allow_html=True)

    for r in filtered:
        score = r.get("score", 0)
        grade = r.get("grade", "N/A")
        rec = r.get("recommendation", "N/A")
        rec_color = {"Shortlist": "#22c55e", "Maybe": "#f59e0b", "Reject": "#ef4444"}.get(rec, "#888")

        with st.expander(
            f"👤 {r.get('candidate_name','?')}   |   💼 {r.get('job_role','?')}   |   "
            f"Score: {score}/100   |   {rec}"
        ):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Score", f"{score}/100")
            with col2:
                st.metric("Grade", grade)
            with col3:
                st.markdown(
                    f"<div style='padding-top:0.8rem; font-weight:600; color:{rec_color};'>{rec}</div>",
                    unsafe_allow_html=True
                )

            if r.get("strengths"):
                st.markdown("**✅ Strengths:**")
                for s in r["strengths"]:
                    st.markdown(f"  - {s}")

            if r.get("weaknesses"):
                st.markdown("**⚠️ Weaknesses:**")
                for w in r["weaknesses"]:
                    st.markdown(f"  - {w}")

            if r.get("summary"):
                st.info(f"📝 {r['summary']}")

            if r.get("timestamp"):
                st.caption(f"🕐 Interviewed at: {r['timestamp']}")
