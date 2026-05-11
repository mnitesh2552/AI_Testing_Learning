import chromadb
from sentence_transformers import SentenceTransformer

CHROMA_PATH = "./chroma_db"

print("Loading embedding model for retriever (Nomic Embed)...")
model = SentenceTransformer("nomic-ai/nomic-embed-text-v1.5", trust_remote_code=True)

print("Connecting to ChromaDB...")
client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection(
    name="rag_documents", 
    metadata={"hnsw:space": "cosine"}
)

def retrieve(query: str, top_k: int = 5) -> list[dict]:
    query_embedding = model.encode([query], convert_to_numpy=True).tolist()[0]
    
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )
    
    retrieved = []
    if results["documents"] and len(results["documents"]) > 0:
        docs = results["documents"][0]
        metas = results["metadatas"][0]
        distances = results["distances"][0]
        
        for doc, meta, dist in zip(docs, metas, distances):
            retrieved.append({
                "chunk_text": doc,
                "source": meta["source"],
                "page": meta["page"],
                "chunk_index": meta["chunk_index"],
                "distance": float(dist)
            })
            
    return retrieved

def get_all_chunks() -> list[dict]:
    results = collection.get(include=["documents", "metadatas"])
    
    all_chunks = []
    if results["documents"]:
        docs = results["documents"]
        metas = results["metadatas"]
        
        for doc, meta in zip(docs, metas):
            all_chunks.append({
                "chunk_text": doc,
                "source": meta["source"],
                "page": meta["page"],
                "chunk_index": meta["chunk_index"]
            })
            
    return all_chunks
