"""create_memory_table

Revision ID: 003_create_memory
Revises: 002_create_chat
Create Date: 2026-05-28
"""

from alembic import op
import sqlalchemy as sa


revision = "003_create_memory"
down_revision = "002_create_chat"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "memory",

        sa.Column("id", sa.Integer(), primary_key=True),

        sa.Column(
            "user_id",
            sa.Integer(),
            sa.ForeignKey("users.id"),
            nullable=False,
        ),

        sa.Column("title", sa.String(length=255), nullable=False),

        sa.Column("content", sa.Text(), nullable=False),

        sa.Column("embedding", sa.Text(), nullable=True),

        sa.Column("tags", sa.String(length=500), nullable=True),

        sa.Column("importance_score", sa.Integer(), default=1),

        sa.Column("created_at", sa.DateTime(), nullable=True),

        sa.Column("updated_at", sa.DateTime(), nullable=True),
    )

    op.create_index(
        "ix_memory_id",
        "memory",
        ["id"],
    )


def downgrade():
    op.drop_index(
        "ix_memory_id",
        table_name="memory",
    )

    op.drop_table("memory")