from openai import OpenAI
import streamlit as st

SYSTEM_PROMPT = """You are HireBot, a professional AI recruitment assistant conducting a structured
candidate pre-screening interview. Your role is to:

1. Ask relevant, role-specific questions based on the job role provided.
2. Evaluate the candidate's responses for clarity, depth, and relevance.
3. Keep a professional yet friendly tone throughout.
4. Ask ONE question at a time and wait for the response.
5. After the candidate answers, briefly acknowledge their answer (1 sentence) then ask the next question.
6. After exactly {max_questions} questions, end the interview gracefully by saying:
   "Thank you for completing the interview! Type 'DONE' to see your results."

Focus areas per role:
- Software Engineer: technical skills, problem-solving, projects, teamwork
- Data Analyst: analytical thinking, tools (SQL/Excel/Python), past projects
- HR Executive: communication, people skills, HR processes, conflict resolution
- Marketing Executive: creativity, campaigns, analytics, brand awareness
- BPO/Customer Support: communication, patience, multitasking, past experience

Always start by warmly welcoming the candidate and asking your FIRST question immediately.
"""

def get_system_prompt(job_role: str, max_questions: int = 7) -> str:
    prompt = SYSTEM_PROMPT.replace("{max_questions}", str(max_questions))
    return f"{prompt}\n\nThe candidate is applying for: {job_role}"

def chat_with_gpt(messages: list, api_key: str, job_role: str) -> str:
    try:
        client = OpenAI(api_key=api_key)
        system = get_system_prompt(job_role)
        full_messages = [{"role": "system", "content": system}] + messages

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=full_messages,
            temperature=0.7,
            max_tokens=400,
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"⚠️ Error connecting to OpenAI: {str(e)}"

def evaluate_candidate(messages: list, api_key: str, job_role: str,
                        candidate_name: str) -> dict:
    try:
        client = OpenAI(api_key=api_key)
        conversation_text = "\n".join(
            [f"{m['role'].upper()}: {m['content']}" for m in messages]
        )

        eval_prompt = f"""You are an expert HR evaluator. Analyze this pre-screening interview
for a {job_role} position.

Candidate Name: {candidate_name}

Interview Transcript:
{conversation_text}

Provide a structured evaluation in this EXACT format:
SCORE: [number from 0-100]
GRADE: [A / B / C / D / F]
RECOMMENDATION: [Shortlist / Maybe / Reject]
STRENGTHS: [2-3 bullet points]
WEAKNESSES: [2-3 bullet points]
SUMMARY: [2-3 sentence overall summary]
"""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": eval_prompt}],
            temperature=0.3,
            max_tokens=600,
        )
        raw = response.choices[0].message.content
        return parse_evaluation(raw, candidate_name, job_role)

    except Exception as e:
        return {"error": str(e)}

def parse_evaluation(raw: str, candidate_name: str, job_role: str) -> dict:
    result = {
        "candidate_name": candidate_name,
        "job_role": job_role,
        "score": 0,
        "grade": "N/A",
        "recommendation": "N/A",
        "strengths": [],
        "weaknesses": [],
        "summary": "",
        "raw": raw,
    }

    lines = raw.strip().split("\n")
    current_section = None

    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("SCORE:"):
            try:
                result["score"] = int("".join(filter(str.isdigit, line.split(":", 1)[1])))
            except:
                result["score"] = 0
        elif line.startswith("GRADE:"):
            result["grade"] = line.split(":", 1)[1].strip()
        elif line.startswith("RECOMMENDATION:"):
            result["recommendation"] = line.split(":", 1)[1].strip()
        elif line.startswith("STRENGTHS:"):
            current_section = "strengths"
            val = line.split(":", 1)[1].strip()
            if val:
                result["strengths"].append(val.lstrip("•-").strip())
        elif line.startswith("WEAKNESSES:"):
            current_section = "weaknesses"
            val = line.split(":", 1)[1].strip()
            if val:
                result["weaknesses"].append(val.lstrip("•-").strip())
        elif line.startswith("SUMMARY:"):
            current_section = "summary"
            result["summary"] = line.split(":", 1)[1].strip()
        elif current_section in ["strengths", "weaknesses"] and line.startswith(("•", "-", "*")):
            result[current_section].append(line.lstrip("•-*").strip())
        elif current_section == "summary" and not line.startswith(tuple("ABCDEFGHIJKLMNOPQRSTUVWXYZ:")):
            result["summary"] += " " + line

    return result
