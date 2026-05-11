import os
import glob
import fitz  # PyMuPDF
import chromadb
from sentence_transformers import SentenceTransformer
import time

DATA_DIR = "./data"
CHROMA_PATH = "./chroma_db"
CHUNK_SIZE = 500
OVERLAP = 100

def chunk_text(text, chunk_size, overlap):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def main():
    start_time = time.time()
    
    print("Loading embedding model (Nomic Embed)...")
    model = SentenceTransformer("nomic-ai/nomic-embed-text-v1.5", trust_remote_code=True)
    
    print("Initializing ChromaDB...")
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_or_create_collection(
        name="rag_documents", 
        metadata={"hnsw:space": "cosine"}
    )
    
    pdf_files = glob.glob(os.path.join(DATA_DIR, "*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in {DATA_DIR}. Please drop PDFs there and run again.")
        return

    total_chunks = 0
    
    for pdf_path in pdf_files:
        filename = os.path.basename(pdf_path)
        print(f"Processing: {filename}")
        
        try:
            doc = fitz.open(pdf_path)
        except Exception as e:
            print(f"Error opening {filename}: {e}")
            continue
            
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text("text")
            
            if not text.strip():
                continue
                
            page_chunks = chunk_text(text, CHUNK_SIZE, OVERLAP)
            
            if not page_chunks:
                continue
                
            embeddings = model.encode(page_chunks, convert_to_numpy=True)
            
            ids = []
            documents = []
            metadatas = []
            
            for i, chunk in enumerate(page_chunks):
                chunk_id = f"{filename}_p{page_num+1}_c{i}"
                ids.append(chunk_id)
                documents.append(chunk)
                metadatas.append({
                    "source": filename,
                    "page": page_num + 1,
                    "chunk_index": i
                })
                total_chunks += 1
                
            collection.add(
                ids=ids,
                embeddings=embeddings.tolist(),
                documents=documents,
                metadatas=metadatas
            )
            
        doc.close()
        
    end_time = time.time()
    
    print("\n" + "="*40)
    print("--- Ingestion Summary ---")
    print(f"Total PDFs processed: {len(pdf_files)}")
    print(f"Total chunks created: {total_chunks}")
    print(f"Time taken: {end_time - start_time:.2f} seconds")
    print("="*40 + "\n")

if __name__ == "__main__":
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"Created {DATA_DIR} directory. Please add PDFs to it and run this script again.")
    else:
        main()
