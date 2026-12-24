"""add storage path to datasets

Revision ID: f015fd7edc49
Revises: 3bb68099ad4e
Create Date: 2026-12-24 19:04:43.470519

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f015fd7edc49'
down_revision: Union[str, Sequence[str], None] = '3bb68099ad4e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "datasets",
        sa.Column("storage_path", sa.String(length=500), nullable=True),
    )

    op.execute(
        "UPDATE datasets "
        "SET storage_path = 'storage/datasets/legacy.csv'"
    )

    op.alter_column(
        "datasets",
        "storage_path",
        existing_type=sa.String(length=500),
        nullable=False,
    )


def downgrade() -> None:
    op.drop_column("datasets", "storage_path")