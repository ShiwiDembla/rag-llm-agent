from sqlalchemy import Column, Integer, String, DateTime, Index
from backend.services.db_service import Base
from pgvector.sqlalchemy import Vector
from datetime import datetime, timezone
# Docs Model 
class DocsModel(Base):
    __tablename__ = "rag_docs"
    id = Column(Integer, nullable=False, unique=True)
    doc_type = Column(String,nullable=False)
    doc_name = Column(String,nullable=False)
    user = Column(String, nullable=False)
    content = Column(String, nullable=False)
    created_at = Column(DateTime, default=lambda:datetime.now(timezone.utc), nullable=False)
    embeddings = Column(Vector(384))

    __table_args__ = Index(
            "doc_idx", "content"
            "emb_idx", "embeddings"
    )
    