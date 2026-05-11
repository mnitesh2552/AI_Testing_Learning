import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from groq import Groq
from retriever import retrieve, get_all_chunks

load_dotenv()

app = FastAPI(title="Local RAG API")

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

class QueryRequest(BaseModel):
    question: str

@app.get("/")
async def serve_index():
    return FileResponse("static/index.html")

@app.get("/api/chunks")
async def api_get_chunks():
    chunks = get_all_chunks()
    return chunks

@app.post("/api/query")
async def api_query(request: QueryRequest):
    question = request.question
    
    retrieved_chunks = retrieve(question, top_k=5)
    
    context_text = ""
    for i, chunk in enumerate(retrieved_chunks, 1):
        context_text += f"{i}. [Source: {chunk['source']}, Page: {chunk['page']}]\n{chunk['chunk_text']}\n\n"
        
    prompt = f"""You are a helpful assistant. Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know based on the provided documents."

Context:
{context_text}

Question: {question}
Answer:"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    answer = response.choices[0].message.content
    
    return {
        "answer": answer,
        "retrieved_chunks": retrieved_chunks
    }
