from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from openai import OpenAI
import os

from app.db.database import SessionLocal
from app.llm.embeddings import get_embedding
from app.llm.retrieval import find_similar_chunks
from app.llm.prompt import build_prompt

router = APIRouter()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/chat")
def chat(payload: dict, db: Session = Depends(get_db)):
    question = payload["question"]

    embedding = get_embedding(question)
    chunks = find_similar_chunks(db, embedding)
    prompt = build_prompt(chunks, question)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )

    return {
        "answer": response.choices[0].message.content
    }
