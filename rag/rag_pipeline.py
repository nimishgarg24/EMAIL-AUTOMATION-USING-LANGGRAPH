import os
from typing import List

from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import FAISS

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()

# --------------------------------------------------
# Configuration
# --------------------------------------------------
POLICY_PDF_PATH = "data/AIRLINES_POLICY_EXTENDED.pdf"
VECTOR_STORE_DIR = "rag/vector_store"

EMBEDDING_MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL", "all-MiniLM-L6-v2"
)

os.makedirs(VECTOR_STORE_DIR, exist_ok=True)

# --------------------------------------------------
# Embeddings (loaded once)
# --------------------------------------------------
embeddings = SentenceTransformerEmbeddings(
    model_name=EMBEDDING_MODEL_NAME
)

# --------------------------------------------------
# Build vector store (ONE-TIME)
# --------------------------------------------------
def build_vector_store():
    print("📄 Loading policy PDF...")
    loader = PyPDFLoader(POLICY_PDF_PATH)
    documents = loader.load()

    print("✂️ Splitting document into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = text_splitter.split_documents(documents)

    print("🔢 Creating embeddings & FAISS index...")
    vector_store = FAISS.from_documents(
        chunks,
        embedding=embeddings
    )

    print("💾 Saving vector store to disk...")
    vector_store.save_local(VECTOR_STORE_DIR)

    print("✅ Vector store built successfully!")


# --------------------------------------------------
# Load vector store
# --------------------------------------------------
def load_vector_store():
    if not os.path.exists(VECTOR_STORE_DIR):
        raise RuntimeError(
            "Vector store not found. Run build_vector_store() first."
        )

    return FAISS.load_local(
        VECTOR_STORE_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )


# --------------------------------------------------
# Retrieve relevant policy context
# --------------------------------------------------
def retrieve_context(query: str, top_k: int = 3) -> List[str]:
    vector_store = load_vector_store()
    retriever = vector_store.as_retriever(
        search_kwargs={"k": top_k}
    )

    docs = retriever.invoke(query)

    return [doc.page_content for doc in docs]
