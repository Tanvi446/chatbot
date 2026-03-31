from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

# Setup the AI "Memory"
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vector_db = Chroma(
    collection_name="financial_news",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

def store_in_vector_db(fresh_news):
    if not fresh_news:
        return
        
    docs = []
    for item in fresh_news:
        # We create a "Document" which the Chatbot can read
        doc = Document(
            page_content=f"Ticker: {item['ticker']}\nHeadline: {item['title']}\nSummary: {item['content']}",
            metadata={"ticker": item['ticker'], "link": item['link']}
        )
        docs.append(doc)
    
    vector_db.add_documents(docs)
    print(f"🧠 AI Memory Updated: {len(docs)} new items vectorized.")