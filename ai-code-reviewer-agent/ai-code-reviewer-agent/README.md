# 💻 AI Code Reviewer Agent

An AI-powered code review assistant built with LangGraph, Groq (Llama 3.1), and Streamlit.

## Features
- **Bug Detection** — Identifies potential bugs, logic errors, and edge cases
- **Performance Analysis** — Time/space complexity with Big O notation
- **Security Review** — Common vulnerabilities (SQL injection, XSS, etc.)
- **Code Quality** — DRY, SOLID principles, naming conventions
- **Auto Documentation** — Generates docstrings and code explanations
- **Improved Version** — Rewrites code with best practices
- **Multi-Language** — Python, JS, Java, C++, Go, Rust, and more
- **Chat Memory** — Follow-up questions for deeper analysis

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Add your Groq API key to `.env`:
```
GROQ_API_KEY=your_key_here
```

3. Run the app:
```bash
streamlit run frontend.py
```

## Tech Stack
- **LangGraph** — Agent orchestration with memory
- **Groq (Llama 3.1 8B)** — Fast AI inference
- **Streamlit** — Interactive web UI
- **SQLite** — Review history persistence
