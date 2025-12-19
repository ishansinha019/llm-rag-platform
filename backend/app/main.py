from fastapi import FastAPI
from sqlalchemy import text
from app.api.chat import router as chat_router
from app.db.database import engine
from app.models.base import Base

app = FastAPI()

@app.on_event("startup")
def on_startup():
    # ✅ Enable pgvector extension (runs only once)
    with engine.connect() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        conn.commit()

    # ✅ Now create tables safely
    Base.metadata.create_all(bind=engine)

app.include_router(chat_router)
