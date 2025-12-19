from sqlalchemy.orm import Session
from app.models.chunk import DocumentChunk

def find_similar_chunks(db: Session, embedding, k=5):
    return (
        db.query(DocumentChunk)
        .order_by(DocumentChunk.embedding.l2_distance(embedding))
        .limit(k)
        .all()
    )
