"""create_tasks_table

Revision ID: 006_create_tasks
Revises: 005_create_plugins
Create Date: 2026-05-28
"""

from alembic import op
import sqlalchemy as sa


revision = "006_create_tasks"
down_revision = "005_create_plugins"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "ai_tasks",

        sa.Column("id", sa.Integer(), primary_key=True),

        sa.Column(
            "user_id",
            sa.Integer(),
            sa.ForeignKey("users.id"),
            nullable=False,
        ),

        sa.Column("task_name", sa.String(length=255), nullable=False),

        sa.Column("description", sa.Text(), nullable=True),

        sa.Column("status", sa.String(length=100), nullable=False),

        sa.Column("priority", sa.String(length=50), nullable=False),

        sa.Column("input_data", sa.JSON(), nullable=True),

        sa.Column("output_data", sa.JSON(), nullable=True),

        sa.Column("error_message", sa.Text(), nullable=True),

        sa.Column("started_at", sa.DateTime(), nullable=True),

        sa.Column("completed_at", sa.DateTime(), nullable=True),

        sa.Column("created_at", sa.DateTime(), nullable=True),
    )

    op.create_index(
        "ix_ai_tasks_id",
        "ai_tasks",
        ["id"],
    )


def downgrade():
    op.drop_index(
        "ix_ai_tasks_id",
        table_name="ai_tasks",
    )

    op.drop_table("ai_tasks")