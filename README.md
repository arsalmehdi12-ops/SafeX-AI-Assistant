# 🤖 SafeX AI Assistant

<p align="center">
  <img src="assets/logo.png" width="180" alt="SafeX Solutions Logo">
</p>

<p align="center">
  <b>AI-Powered FAQ Chatbot using Retrieval-Augmented Generation (RAG)</b>
</p>

<p align="center">
Built with <b>LangChain</b>, <b>FAISS</b>, <b>Google Gemini</b>, <b>Hugging Face Embeddings</b>, and <b>Streamlit</b>.
</p>

---

## 📌 Project Overview

SafeX AI Assistant is a **Retrieval-Augmented Generation (RAG)** chatbot developed as an AI prototype for **SafeX Solutions**.

The chatbot retrieves information from the SafeX website and generates responses grounded in the retrieved content instead of relying solely on the language model. This approach helps reduce hallucinations and provides more reliable answers for users exploring SafeX's services, mission, and offerings. SafeX provides technology, cybersecurity, AI, marketing, and digital services globally. :contentReference[oaicite:0]{index=0}

---

# 📸 Application Preview

<p align="center">
<img src="images/homepage.png" width="100%">
</p>

---

# ✨ Features

✅ AI-powered FAQ Assistant

✅ Retrieval-Augmented Generation (RAG)

✅ Semantic Search using FAISS

✅ Google Gemini Integration

✅ Hugging Face Sentence Embeddings

✅ Website Knowledge Base

✅ Interactive Chat Interface

✅ Conversation History

✅ Modern Streamlit UI

✅ SafeX Branding

---

# 🧠 How It Works

```text
          SafeX Website
                 │
                 ▼
         Website Scraper
                 │
                 ▼
      Clean & Extract Text
                 │
                 ▼
      Text Chunking
                 │
                 ▼
 HuggingFace Embeddings
                 │
                 ▼
          FAISS Vector DB
                 │
                 ▼
         User Question
                 │
                 ▼
     Similarity Search
                 │
                 ▼
     Relevant Chunks
                 │
                 ▼
      Google Gemini
                 │
                 ▼
        Final Answer
```

---

# 🛠 Tech Stack

| Category | Technology |
|-----------|------------|
| Language | Python |
| LLM | Google Gemini |
| Framework | LangChain |
| Vector Database | FAISS |
| Embeddings | sentence-transformers/all-MiniLM-L6-v2 |
| Frontend | Streamlit |
| Web Scraping | Requests + BeautifulSoup |
| Environment | Python Dotenv |

---

# 📂 Project Structure

```text
SafeX-Chatbot/

│
├── app.py
├── chatbot.py
├── scraper.py
├── vector_store.py
├── test_retrieval.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── assets/
│      logo.png
│
├── images/
│      homepage.png
│
├── data/
│      safex.txt
│
└── vector_db/
       index.faiss
       index.pkl
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/SafeX-AI-Assistant.git
```

Go into the project

```bash
cd SafeX-AI-Assistant
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GOOGLE_API_KEY=YOUR_API_KEY
```

---

# 🚀 Run the Project

First scrape the website

```bash
python scraper.py
```

Create the vector database

```bash
python vector_store.py
```

Launch the chatbot interface

```bash
streamlit run app.py
```

---

# 💬 Example Questions

- What services does SafeX provide?
- What is SafeX Solutions?
- Does SafeX offer AI Automation?
- Tell me about the Skill Development Centre.
- How can I contact SafeX?
- Where is SafeX located?

---

# 🎯 Learning Outcomes

During this project I learned how to:

- Build a Retrieval-Augmented Generation (RAG) pipeline
- Convert website content into semantic embeddings
- Store and search vectors using FAISS
- Integrate Google Gemini with LangChain
- Develop an interactive AI chatbot using Streamlit
- Design a user-friendly AI interface
- Apply prompt engineering for grounded responses

---

# 🔮 Future Improvements

- Multi-page website indexing
- Source citations with page references
- Voice-based interaction
- Chat history persistence
- Admin dashboard
- WhatsApp integration
- Docker deployment
- Cloud hosting

---

# 👨‍💻 Author

**SYED ARSAL MEHDI**

BS Artificial Intelligence Student

Interested in:

- Artificial Intelligence
- Machine Learning
- Large Language Models
- Retrieval-Augmented Generation (RAG)
- AI Automation
- Generative AI

---

# 📄 License

This project was developed for educational and portfolio purposes.

Website content belongs to **SafeX Solutions** and was used solely for demonstrating an AI-powered information retrieval prototype. Please refer to the official SafeX website for the latest company information. :contentReference[oaicite:1]{index=1}

---

## ⭐ If you found this project useful, consider giving it a star!