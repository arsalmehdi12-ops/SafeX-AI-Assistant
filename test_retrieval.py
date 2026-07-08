from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS database
db = FAISS.load_local(
    "vector_db",
    embeddings,
    allow_dangerous_deserialization=True
)

# Ask a question
query = "What services does SafeX provide?"

# Retrieve top 3 matching chunks
results = db.similarity_search(query, k=3)

print("=" * 60)
print("Retrieved Chunks")
print("=" * 60)

for i, doc in enumerate(results, start=1):
    print(f"\nResult {i}\n")
    print(doc.page_content)