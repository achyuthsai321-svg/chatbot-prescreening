# 🤖 HireBot — Chatbot-Based Candidate Pre-Screening Platform

> An AI-powered recruitment chatbot that conducts structured pre-screening interviews,
> evaluates candidates automatically, and provides hiring recommendations.
> Built with **Python**, **Streamlit**, and **OpenAI GPT**.

---

## 📸 Features

| Feature | Description |
|---|---|
| 💬 AI Interview | Role-specific questions powered by GPT-3.5 Turbo |
| 📊 Auto Evaluation | Score (0–100), Grade (A–F), and Recommendation |
| 📁 Dashboard | View all candidates in one session |
| 🔒 Secure | API key entered at runtime, never stored |
| 🎨 Modern UI | Dark-themed, responsive Streamlit interface |

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Streamlit** — Web UI
- **OpenAI GPT-3.5 Turbo** — Conversational AI & evaluation engine
- **openai** Python SDK

---

## 📁 Project Structure

```
chatbot-prescreening/
├── app.py                  # Main Streamlit entry point
├── requirements.txt        # Python dependencies
├── .gitignore
├── README.md
├── pages/
│   ├── __init__.py
│   ├── home.py             # Landing / home page
│   ├── chatbot.py          # Interview chatbot UI
│   ├── dashboard.py        # Candidate results dashboard
│   └── about.py            # Project info page
└── utils/
    ├── __init__.py
    ├── session.py          # Streamlit session state manager
    └── gpt_engine.py       # OpenAI API integration & evaluation
```

---

## 🚀 Setup & Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/chatbot-prescreening.git
cd chatbot-prescreening
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

### 5. Open in browser

Visit `http://localhost:8501`

---

## 🔑 OpenAI API Key

1. Go to [platform.openai.com](https://platform.openai.com/api-keys)
2. Create a new API key
3. On the app's **Start Interview** page, paste your key in the provided field
4. The key is only stored in your browser session — never saved to disk

---

## 🎯 Supported Job Roles

- Software Engineer
- Data Analyst
- HR Executive
- Marketing Executive
- BPO / Customer Support
- Business Analyst
- UI/UX Designer
- Sales Executive

---

## 📊 Evaluation Output

After the interview, the AI evaluates:

| Output | Description |
|---|---|
| **Score** | 0–100 numeric score |
| **Grade** | A / B / C / D / F |
| **Recommendation** | Shortlist / Maybe / Reject |
| **Strengths** | 2–3 positive highlights |
| **Weaknesses** | 2–3 areas to improve |
| **Summary** | 2–3 sentence overall assessment |

---

## 📦 Deploy on Streamlit Cloud (Free)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set **Main file path** to `app.py`
5. Deploy! 🎉

---

## 📚 Academic Details

- **Project Title:** Chatbot-Based Candidate Pre-Screening Platform
- **Domain:** Human Resource Technology / Artificial Intelligence
- **Technology:** Natural Language Processing, Conversational AI
- **Use Case:** Mass Hiring / High-Volume Recruitment

---

## 📄 License

MIT License — Free to use for academic and personal projects.

---

> Built with ❤️ using Python, Streamlit, and OpenAI GPT
