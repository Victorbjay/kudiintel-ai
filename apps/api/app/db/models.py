from __future__ import annotations

import uuid
from datetime import datetime
from enum import StrEnum

from pgvector.sqlalchemy import Vector
from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

# Output size of the local all-MiniLM-L6-v2 embedding model.
EMBEDDING_DIM = 384


class ConfidenceTier(StrEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


_TIER_CHECK = "confidence_tier IN ({})".format(
    ", ".join(f"'{t.value}'" for t in ConfidenceTier)
)


class Prospect(Base):
    __tablename__ = "prospects"
    __table_args__ = (
        Index(
            "ix_prospects_embedding_hnsw",
            "embedding",
            postgresql_using="hnsw",
            postgresql_ops={"embedding": "vector_cosine_ops"},
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    name: Mapped[str] = mapped_column(String(255))
    state: Mapped[str] = mapped_column(String(64), index=True)
    buyer_category: Mapped[str] = mapped_column(String(64), index=True)
    embedding: Mapped[list[float] | None] = mapped_column(
        Vector(EMBEDDING_DIM), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    attributes: Mapped[list[ProspectAttribute]] = relationship(
        back_populates="prospect", cascade="all, delete-orphan"
    )
    scores: Mapped[list[LeadScore]] = relationship(
        back_populates="prospect", cascade="all, delete-orphan"
    )


class ProspectAttribute(Base):
    """One AI-extracted fact about a prospect, such as flock size. Must cite its source."""

    __tablename__ = "prospect_attributes"
    __table_args__ = (
        CheckConstraint(_TIER_CHECK, name="ck_prospect_attributes_confidence_tier"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    prospect_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("prospects.id", ondelete="CASCADE"), index=True
    )
    name: Mapped[str] = mapped_column(String(64))
    value: Mapped[str] = mapped_column(Text)
    source_url: Mapped[str] = mapped_column(Text)
    confidence_tier: Mapped[str] = mapped_column(String(16))
    extracted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    prospect: Mapped[Prospect] = relationship(back_populates="attributes")


class LeadScore(Base):
    """A 0-100 purchase-potential score. Must cite the source behind its rationale."""

    __tablename__ = "lead_scores"
    __table_args__ = (
        CheckConstraint("score BETWEEN 0 AND 100", name="ck_lead_scores_range"),
        CheckConstraint(_TIER_CHECK, name="ck_lead_scores_confidence_tier"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    prospect_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("prospects.id", ondelete="CASCADE"), index=True
    )
    score: Mapped[int] = mapped_column(Integer)
    rationale: Mapped[str] = mapped_column(Text)
    source_url: Mapped[str] = mapped_column(Text)
    confidence_tier: Mapped[str] = mapped_column(String(16))
    scored_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    prospect: Mapped[Prospect] = relationship(back_populates="scores")
