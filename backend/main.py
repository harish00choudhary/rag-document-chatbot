# main.py
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil, os

from document_loader import load_and_split
from vector_store import create_vector_store
from rag_pipeline import build_rag_chain

app = FastAPI()
vector_store = None   # in-memory for now

class QuestionRequest(BaseModel):
    question: str

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    global vector_store
    
    # Save file
    file_path = f"data/{file.filename}"
    os.makedirs("data", exist_ok=True)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    
    # Process
    chunks = load_and_split(file_path)
    vector_store = create_vector_store(chunks)
    
    return {"message": f"Processed {len(chunks)} chunks from {file.filename}"}


@app.post("/ask")
async def ask_question(request: QuestionRequest):
    if not vector_store:
        return {"error": "Please upload a document first"}
    
    chain = build_rag_chain(vector_store)
    answer = chain.invoke(request.question)
    
    return {"answer": answer}