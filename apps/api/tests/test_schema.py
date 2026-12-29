from sqlalchemy.dialects import postgresql
from sqlalchemy.schema import CreateIndex, CreateTable

from app.db.base import Base
from app.db.models import EMBEDDING_DIM, ConfidenceTier, Prospect


def compile_ddl(statement) -> str:
    return str(statement.compile(dialect=postgresql.dialect()))


def test_embedding_column_matches_minilm_output() -> None:
    column = Prospect.__table__.c.embedding

    assert column.type.dim == EMBEDDING_DIM == 384
    assert "VECTOR(384)" in compile_ddl(CreateTable(Prospect.__table__))


def test_embedding_index_uses_hnsw_cosine() -> None:
    (index,) = [
        i for i in Prospect.__table__.indexes if i.name == "ix_prospects_embedding_hnsw"
    ]

    ddl = compile_ddl(CreateIndex(index))

    assert "USING hnsw" in ddl
    assert "vector_cosine_ops" in ddl


def test_every_attribute_and_score_requires_source_and_tier() -> None:
    for table_name in ("prospect_attributes", "lead_scores"):
        table = Base.metadata.tables[table_name]
        for column_name in ("source_url", "confidence_tier"):
            assert table.c[column_name].nullable is False, f"{table_name}.{column_name}"


def test_confidence_tier_check_allows_only_known_tiers() -> None:
    for table_name in ("prospect_attributes", "lead_scores"):
        ddl = compile_ddl(CreateTable(Base.metadata.tables[table_name]))

        for tier in ConfidenceTier:
            assert f"'{tier.value}'" in ddl
        assert "'certain'" not in ddl


def test_lead_score_is_bounded_to_0_100() -> None:
    ddl = compile_ddl(CreateTable(Base.metadata.tables["lead_scores"]))

    assert "BETWEEN 0 AND 100" in ddl


def test_child_rows_are_deleted_with_their_prospect() -> None:
    for table_name in ("prospect_attributes", "lead_scores"):
        foreign_keys = list(Base.metadata.tables[table_name].foreign_keys)

        assert len(foreign_keys) == 1
        assert foreign_keys[0].ondelete == "CASCADE"
