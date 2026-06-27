from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
import time


@dataclass
class Document:
    """
    企业级统一数据结构（RAG核心）
    """

    # ===== 基础字段 =====
    doc_id: str
    chunk_id: Optional[str] = None
    text: str = ""

    # ===== 来源信息 =====
    source_type: str = "unknown"  # wiki / pdf / word / image / qa
    source_name: Optional[str] = None

    # ===== 语义信息 =====
    title: Optional[str] = None
    category: Optional[str] = None

    # ===== 结构信息 =====
    chunk_index: Optional[int] = None
    total_chunks: Optional[int] = None

    # ===== 元数据（企业扩展核心） =====
    metadata: Dict[str, Any] = field(default_factory=dict)

    # ===== 系统字段 =====
    created_at: float = field(default_factory=lambda: time.time())
    updated_at: float = field(default_factory=lambda: time.time())

    def to_dict(self):
        return {
            "doc_id": self.doc_id,
            "chunk_id": self.chunk_id,
            "text": self.text,
            "source_type": self.source_type,
            "source_name": self.source_name,
            "title": self.title,
            "category": self.category,
            "chunk_index": self.chunk_index,
            "total_chunks": self.total_chunks,
            "metadata": self.metadata,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }