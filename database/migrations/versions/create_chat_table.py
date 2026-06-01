"""create_chat_table

Revision ID: 002_create_chat
Revises: 001_create_users
Create Date: 2026-05-28
"""

from alembic import op
import sqlalchemy as sa


revision = "002_create_chat"
down_revision = "001_create_users"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "chat_history",

        sa.Column("id", sa.Integer(), primary_key=True),

        sa.Column(
            "user_id",
            sa.Integer(),
            sa.ForeignKey("users.id"),
            nullable=False,
        ),

        sa.Column("role", sa.String(length=50), nullable=False),

        sa.Column("message", sa.Text(), nullable=False),

        sa.Column("ai_response", sa.Text(), nullable=True),

        sa.Column("metadata_json", sa.JSON(), nullable=True),

        sa.Column("tokens_used", sa.Integer(), default=0),

        sa.Column("model_name", sa.String(length=255), nullable=True),

        sa.Column("response_time", sa.String(length=50), nullable=True),

        sa.Column("created_at", sa.DateTime(), nullable=True),
    )

    op.create_index(
        "ix_chat_history_id",
        "chat_history",
        ["id"],
    )


def downgrade():
    op.drop_index(
        "ix_chat_history_id",
        table_name="chat_history",
    )

    op.drop_table("chat_history")