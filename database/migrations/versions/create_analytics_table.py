"""create_analytics_table

Revision ID: 007_create_analytics
Revises: 006_create_tasks
Create Date: 2026-05-28
"""

from alembic import op
import sqlalchemy as sa


revision = "007_create_analytics"
down_revision = "006_create_tasks"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "analytics",

        sa.Column("id", sa.Integer(), primary_key=True),

        sa.Column(
            "user_id",
            sa.Integer(),
            sa.ForeignKey("users.id"),
            nullable=False,
        ),

        sa.Column("event_name", sa.String(length=255), nullable=False),

        sa.Column("page", sa.String(length=255), nullable=True),

        sa.Column("device", sa.String(length=255), nullable=True),

        sa.Column("browser", sa.String(length=255), nullable=True),

        sa.Column("os", sa.String(length=255), nullable=True),

        sa.Column("ip_address", sa.String(length=100), nullable=True),

        sa.Column("country", sa.String(length=100), nullable=True),

        sa.Column("city", sa.String(length=100), nullable=True),

        sa.Column("session_duration", sa.Float(), default=0),

        sa.Column("created_at", sa.DateTime(), nullable=True),
    )

    op.create_index(
        "ix_analytics_id",
        "analytics",
        ["id"],
    )


def downgrade():
    op.drop_index(
        "ix_analytics_id",
        table_name="analytics",
    )

    op.drop_table("analytics")