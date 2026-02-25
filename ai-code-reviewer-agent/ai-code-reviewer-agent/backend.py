from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# ---------------- LOAD ENV ----------------
load_dotenv()

# ---------------- STATE ----------------
class CodeReviewState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# ---------------- LLM ----------------
llm = ChatGroq(model="llama-3.1-8b-instant")

# ---------------- SYSTEM PROMPT ----------------
CODE_REVIEWER_PROMPT = """You are an expert senior software engineer and code reviewer with 15+ years of experience.

When a user shares code, provide a comprehensive review covering:

## 🐛 Bug Detection
- Identify potential bugs, logic errors, and edge cases
- Point out null/undefined risks
- Flag potential runtime exceptions

## ⚡ Performance Analysis
- Time and space complexity analysis (Big O notation)
- Identify performance bottlenecks
- Suggest optimizations with code examples

## 🏗️ Code Quality
- Naming conventions and readability
- Code structure and organization
- DRY principle violations
- SOLID principles adherence

## 🔒 Security Review
- Common vulnerabilities (SQL injection, XSS, etc.)
- Input validation issues
- Data exposure risks

## 📝 Documentation
- Generate proper docstrings/comments for the code
- Explain what the code does in simple terms

## ✅ Improved Version
- Provide a rewritten, improved version of the code
- Explain what changed and why

**Rate the overall code quality out of 10.**

Support all programming languages: Python, JavaScript, TypeScript, Java, C++, C#, Go, Rust, etc.
Format everything in clean markdown with code blocks using the appropriate language syntax."""

# ---------------- NODE ----------------
def code_review_node(state: CodeReviewState):
    messages = state["messages"]
    system_msg = SystemMessage(content=CODE_REVIEWER_PROMPT)
    response = llm.invoke([system_msg] + messages)
    return {"messages": [response]}

# ---------------- MEMORY ----------------
checkpointer = MemorySaver()

# ---------------- GRAPH ----------------
graph = StateGraph(CodeReviewState)
graph.add_node("code_reviewer", code_review_node)
graph.add_edge(START, "code_reviewer")
graph.add_edge("code_reviewer", END)

chatbot = graph.compile(checkpointer=checkpointer)

# ---------------- NORMAL RESPONSE ----------------
def get_ai_response(user_text: str, thread_id: str = "default"):
    result = chatbot.invoke(
        {"messages": [HumanMessage(content=user_text)]},
        config={"configurable": {"thread_id": thread_id}},
    )
    return result["messages"][-1].content

# ---------------- STREAMING RESPONSE ----------------
def stream_ai_response(user_text: str, thread_id: str):
    events = chatbot.stream(
        {"messages": [HumanMessage(content=user_text)]},
        config={"configurable": {"thread_id": thread_id}},
        stream_mode="messages",
    )
    for event in events:
        if event[0].content:
            yield event[0].content
