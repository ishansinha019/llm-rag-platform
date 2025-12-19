from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.llm.embeddings import get_embedding
from app.llm.retrieval import find_similar_chunks
from app.llm.prompt import build_prompt
import openai

router = APIRouter()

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

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return {"answer": response.choices[0].message.content}
