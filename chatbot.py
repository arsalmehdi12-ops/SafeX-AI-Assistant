import os
from pathlib import Path

from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI

# -----------------------------
# Load Environment Variables
# -----------------------------
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("❌ GOOGLE_API_KEY not found in .env")

print("✅ API Loaded Successfully")

# -----------------------------
# Load Embedding Model
# -----------------------------
print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------
# Load FAISS Database
# -----------------------------
print("Loading vector database...")

db = FAISS.load_local(
    "vector_db",
    embeddings,
    allow_dangerous_deserialization=True
)

print("✅ Vector database loaded!")

# -----------------------------
# Load Gemini
# -----------------------------
print("Loading Gemini...")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3,
)

print("✅ Gemini Ready!")

print("\n========================================")
print("     SafeX AI Assistant")
print("========================================")

# -----------------------------
# Chat Loop
# -----------------------------
while True:

    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    # Retrieve relevant chunks
    docs = db.similarity_search(question, k=3)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are SafeX AI Assistant.

Your job is to answer ONLY using the provided context.

Rules:
1. Only answer questions related to SafeX Solutions.
2. Do NOT use your own knowledge.
3. If the answer is not present in the context, reply exactly:

I couldn't find that information on the SafeX website.

4. Keep answers concise and professional.

=========================
CONTEXT
=========================

{context}

=========================
QUESTION
=========================

{question}

=========================
ANSWER
=========================
"""

    response = llm.invoke(prompt)

    print("\nAnswer:\n")
    print(response.content)