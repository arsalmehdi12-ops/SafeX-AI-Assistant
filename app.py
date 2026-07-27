import os
from pathlib import Path

import streamlit as st
from PIL import Image
from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="SafeX AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------
# Load Environment Variables
# -------------------------
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

# -------------------------
# Logo
# -------------------------
logo_path = Path("assets/logo.png")
has_logo = logo_path.exists()

if has_logo:
    logo = Image.open(logo_path)
    st.logo(logo)  # small logo in the top header bar

# Avatars for chat bubbles
ASSISTANT_AVATAR = str(logo_path) if has_logo else "🤖"
USER_AVATAR = "🙂"

# -------------------------
# Custom CSS — Premium Indigo/Violet Theme (compact + fixed contrast)
# -------------------------
st.markdown("""
<style>

/* ---- Whole app background ---- */
.stApp {
    background:
        radial-gradient(circle at 10% 0%, rgba(124, 92, 224, 0.10), transparent 40%),
        radial-gradient(circle at 90% 10%, rgba(91, 79, 224, 0.08), transparent 45%),
        #f7f7fb;
    color: #2c2a4a;
}

/* ---- Header bar: keep for st.logo, blend into background ---- */
header[data-testid="stHeader"] {
    background: transparent !important;
    visibility: visible !important;
}
header[data-testid="stHeader"] [data-testid="stToolbar"] {
    visibility: hidden;
}
footer { visibility: hidden; }

/* ---- Bottom bar behind chat input ---- */
div[data-testid="stBottom"] {
    background: linear-gradient(180deg, rgba(247,247,251,0), #f7f7fb 40%) !important;
}
div[data-testid="stBottom"] > div,
div[data-testid="stBottomBlockContainer"] {
    background: transparent !important;
}

.block-container {
    max-width: 880px;
    padding-top: 2rem;
    padding-bottom: 7rem;
}

/* ---- Hero section ---- */
.hero-wrap { text-align: center; margin-bottom: 1.8rem; }

.hero-badge {
    display: inline-block;
    padding: 6px 16px;
    background: #ece9fe;
    color: #6d4fe0;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    margin-bottom: 14px;
}

.hero-title {
    font-size: 2.3rem;
    font-weight: 800;
    color: #241f45 !important;
    margin: 0;
    letter-spacing: -0.02em;
}

.hero-title span {
    background: linear-gradient(90deg, #7c5ce0, #5b4fe0 60%, #a06be0);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    color: #6b6690 !important;
    font-size: 1rem;
    margin-top: 0.5rem;
    max-width: 540px;
    margin-left: auto;
    margin-right: auto;
}

/* ---- Sidebar: compact, no-scroll ---- */
section[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #ece9f7;
}

section[data-testid="stSidebar"] > div {
    padding-top: 0.6rem;
}

section[data-testid="stSidebar"] * {
    color: #2c2a4a !important;
}

.sidebar-logo-card {
    display: flex;
    justify-content: center;
    margin-bottom: 2px;
}
.sidebar-logo-card img {
    max-width: 52px;
    border-radius: 10px;
}

.sidebar-brand {
    text-align: center;
    font-weight: 800;
    font-size: 0.95rem;
    color: #4c3aa8 !important;
    margin: 2px 0 0 0;
}
.sidebar-tagline {
    text-align: center;
    font-size: 0.72rem;
    color: #8b86ad !important;
    margin-bottom: 10px;
}

.sidebar-card {
    background: #f8f7fd;
    border: 1px solid #ece9f7;
    border-radius: 10px;
    padding: 8px 12px;
    margin-bottom: 8px;
    font-size: 0.8rem;
    line-height: 1.35;
}
.sidebar-card h4 {
    margin: 0 0 4px 0;
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.03em;
    color: #6d4fe0 !important;
}

.tech-pill {
    display: inline-block;
    background: #ece9fe;
    color: #5b4fe0 !important;
    border-radius: 999px;
    padding: 2px 8px;
    font-size: 0.68rem;
    margin: 2px 3px 0 0;
}

.example-q {
    font-size: 0.74rem;
    color: #4d4870 !important;
    padding: 2px 0;
}

section[data-testid="stSidebar"] button {
    background: linear-gradient(135deg, #7c5ce0, #5b4fe0) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    box-shadow: 0 4px 10px rgba(108, 92, 231, 0.3) !important;
    width: 100%;
    padding: 4px 0 !important;
    font-size: 0.8rem !important;
}

section[data-testid="stSidebar"] hr { margin: 6px 0; }

/* ---- Chat bubbles: force visible text on white ---- */
div[data-testid="stChatMessage"] {
    background: #ffffff !important;
    border: 1px solid #ece9f7;
    border-radius: 16px;
    padding: 14px 18px;
    margin-bottom: 12px;
    box-shadow: 0 6px 16px rgba(108, 92, 231, 0.08);
}

div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li,
div[data-testid="stChatMessage"] span,
div[data-testid="stChatMessage"] div,
div[data-testid="stChatMessage"] .stMarkdown {
    color: #2c2a4a !important;
}

/* ---- Chat input ---- */
div[data-testid="stChatInput"] {
    max-width: 880px;
    margin: 0 auto;
}

div[data-testid="stChatInput"] > div {
    background: #ffffff !important;
    border: 1.5px solid #ddd7fb !important;
    border-radius: 18px !important;
    box-shadow: 0 12px 28px rgba(108, 92, 231, 0.14) !important;
    padding: 6px 10px !important;
}

div[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: #2c2a4a !important;
    font-size: 1.02rem !important;
    min-height: 54px !important;
    padding: 12px 14px !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #a79fd6 !important;
}

div[data-testid="stChatInput"] button {
    background: linear-gradient(135deg, #7c5ce0, #5b4fe0) !important;
    border-radius: 14px !important;
    box-shadow: 0 4px 10px rgba(108, 92, 231, 0.35) !important;
}

.stSpinner > div {
    color: #6d4fe0 !important;
    font-weight: 600;
}

::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-thumb {
    background: rgba(140, 120, 220, 0.35);
    border-radius: 10px;
}
::-webkit-scrollbar-track { background: transparent; }

</style>
""", unsafe_allow_html=True)

# -------------------------
# Load Model Once
# -------------------------
@st.cache_resource
def load_resources():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.load_local(
        "vector_db",
        embeddings,
        allow_dangerous_deserialization=True
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-flash-latest",
        temperature=0.3
    )

    return db, llm

db, llm = load_resources()

# -------------------------
# Sidebar — compact, single-screen, no scroll
# -------------------------
if has_logo:
    st.sidebar.markdown('<div class="sidebar-logo-card">', unsafe_allow_html=True)
    st.sidebar.image(logo, width=52)
    st.sidebar.markdown('</div>', unsafe_allow_html=True)

st.sidebar.markdown('<div class="sidebar-brand">SafeX AI</div>', unsafe_allow_html=True)
st.sidebar.markdown('<div class="sidebar-tagline">AI Assistant for SafeX Solutions</div>', unsafe_allow_html=True)

st.sidebar.markdown("""
<div class="sidebar-card">
<h4>About</h4>
AI-powered FAQ chatbot for SafeX Solutions.
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div class="sidebar-card">
<h4>Tech Stack</h4>
<span class="tech-pill">LangChain</span>
<span class="tech-pill">FAISS</span>
<span class="tech-pill">Gemini</span>
<span class="tech-pill">HuggingFace</span>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div class="sidebar-card">
<h4>💡 Try Asking</h4>
<div class="example-q">• What services does SafeX provide?</div>
<div class="example-q">• How can I contact SafeX?</div>
</div>
""", unsafe_allow_html=True)

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.sidebar.markdown(
    '<div style="text-align:center; font-size:0.68rem; color:#a79fd6; margin-top:6px;">'
    'Built by Sajal Naqvi</div>',
    unsafe_allow_html=True
)

# -------------------------
# Hero / Main Title
# -------------------------
st.markdown("""
<div class="hero-wrap">
    <div class="hero-badge">🔍 AI-POWERED · RAG</div>
    <h1 class="hero-title">🤖 <span>SafeX AI Assistant</span></h1>
    <div class="hero-subtitle">
        Ask anything about SafeX Solutions using AI-powered Retrieval-Augmented Generation.
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------------
# Initialize Chat History
# -------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    avatar = USER_AVATAR if message["role"] == "user" else ASSISTANT_AVATAR
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# -------------------------
# User Input
# -------------------------
if prompt := st.chat_input("Ask your question..."):

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user", avatar=USER_AVATAR):
        st.markdown(prompt)

    docs = db.similarity_search(prompt, k=3)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    final_prompt = f"""
You are SafeX AI Assistant.

Answer ONLY using the context below.

Rules:

- Rules:

- If the user greets you or makes small talk (hi, hello, thanks), reply in a friendly, natural way.
- If the question is about SafeX, answer using ONLY the context below. Do not make up SafeX details.
- If a SafeX-related answer is missing from the context, say: "I couldn't find that information on the SafeX website."
- If the question is NOT about SafeX (general knowledge, coding, etc.), first say briefly: " Here's a general answer:" and then answer it helpfully using your own knowledge."

Context:

{context}

Question:

{prompt}
"""

    with st.chat_message("assistant", avatar=ASSISTANT_AVATAR):

        with st.spinner("Thinking..."):

            response = llm.invoke(final_prompt)

            answer = response.content

            if isinstance(answer, list):
                answer = "".join(
                    block.get("text", "") if isinstance(block, dict) else str(block)
                    for block in answer
                )

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )
