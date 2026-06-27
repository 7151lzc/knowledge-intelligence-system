from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from app.database.database import Base

from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class User(Base):

    __tablename__ = "users"

    id = Column(String, primary_key=True)

    username = Column(String)

    email = Column(String)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

from sqlalchemy import Integer


class Document(Base):

    __tablename__ = "documents"

    id = Column(
        String,
        primary_key=True
    )

    filename = Column(
        String,
        nullable=False
    )

    file_type = Column(
        String
    )

    status = Column(
        String,
        default="uploaded"
    )

    chunk_count = Column(
        Integer,
        default=0
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    chunks = relationship(
    "Chunk",
    back_populates="document"
    )
    

class Chunk(Base):

    __tablename__ = "chunks"

    id = Column(
        String,
        primary_key=True
    )

    document_id = Column(
        String,
        ForeignKey("documents.id")
    )

    chunk_index = Column(
        Integer
    )

    content = Column(
        String
    )

    document = relationship(
        "Document",
        back_populates="chunks"
    )
