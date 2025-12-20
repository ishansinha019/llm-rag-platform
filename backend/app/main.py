from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from sqlalchemy import text
from app.api.chat import router as chat_router
from app.db.database import engine
from app.models.base import Base
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

@app.on_event("startup")
def on_startup():
    # ✅ Enable pgvector extension (runs only once)
    with engine.connect() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        conn.commit()

    # ✅ Now create tables safely
    Base.metadata.create_all(bind=engine)
    
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
