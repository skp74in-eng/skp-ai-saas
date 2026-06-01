"""create_plugins_table

Revision ID: 005_create_plugins
Revises: 004_create_logs
Create Date: 2026-05-28
"""

from alembic import op
import sqlalchemy as sa


revision = "005_create_plugins"
down_revision = "004_create_logs"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "plugins",

        sa.Column("id", sa.Integer(), primary_key=True),

        sa.Column("plugin_name", sa.String(length=255), nullable=False),

        sa.Column("version", sa.String(length=100), nullable=False),

        sa.Column("description", sa.Text(), nullable=True),

        sa.Column("author", sa.String(length=255), nullable=True),

        sa.Column("plugin_type", sa.String(length=100), nullable=True),

        sa.Column("config", sa.JSON(), nullable=True),

        sa.Column("is_enabled", sa.Boolean(), default=True),

        sa.Column("created_at", sa.DateTime(), nullable=True),

        sa.Column("updated_at", sa.DateTime(), nullable=True),
    )

    op.create_index(
        "ix_plugins_id",
        "plugins",
        ["id"],
    )


def downgrade():
    op.drop_index(
        "ix_plugins_id",
        table_name="plugins",
    )

    op.drop_table("plugins")