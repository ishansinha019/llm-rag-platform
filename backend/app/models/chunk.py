from sqlalchemy import Column, String, Text
from pgvector.sqlalchemy import Vector
from .base import Base

class DocumentChunk(Base):
    __tablename__ = "chunks"

    id = Column(String, primary_key=True)
    content = Column(Text)
    embedding = Column(Vector(1536))
