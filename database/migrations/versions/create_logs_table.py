"""create_logs_table

Revision ID: 004_create_logs
Revises: 003_create_memory
Create Date: 2026-05-28
"""

from alembic import op
import sqlalchemy as sa


revision = "004_create_logs"
down_revision = "003_create_memory"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "system_logs",

        sa.Column("id", sa.Integer(), primary_key=True),

        sa.Column(
            "user_id",
            sa.Integer(),
            sa.ForeignKey("users.id"),
            nullable=True,
        ),

        sa.Column("log_level", sa.String(length=50), nullable=False),

        sa.Column("action", sa.String(length=255), nullable=False),

        sa.Column("message", sa.Text(), nullable=False),

        sa.Column("module", sa.String(length=255), nullable=True),

        sa.Column("ip_address", sa.String(length=100), nullable=True),

        sa.Column("device", sa.String(length=255), nullable=True),

        sa.Column("created_at", sa.DateTime(), nullable=True),
    )

    op.create_index(
        "ix_system_logs_id",
        "system_logs",
        ["id"],
    )


def downgrade():
    op.drop_index(
        "ix_system_logs_id",
        table_name="system_logs",
    )

    op.drop_table("system_logs")