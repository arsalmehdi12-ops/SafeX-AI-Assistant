from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Read website text
with open("data/safex.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Split text
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_text(text)

print(f"Total Chunks: {len(chunks)}")

# Load embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create FAISS database
vector_db = FAISS.from_texts(
    texts=chunks,
    embedding=embedding_model
)

# Save database
vector_db.save_local("vector_db")

print("Vector database created successfully!")
