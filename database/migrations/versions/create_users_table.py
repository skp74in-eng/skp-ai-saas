"""create_users_table

Revision ID: 001_create_users
Revises:
Create Date: 2026-05-28
"""

from alembic import op
import sqlalchemy as sa


revision = "001_create_users"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "users",

        sa.Column("id", sa.Integer(), primary_key=True),

        sa.Column("full_name", sa.String(length=255), nullable=False),

        sa.Column("username", sa.String(length=100), nullable=False),

        sa.Column("email", sa.String(length=255), nullable=False),

        sa.Column("hashed_password", sa.String(length=500), nullable=False),

        sa.Column("profile_image", sa.String(length=500), nullable=True),

        sa.Column("bio", sa.Text(), nullable=True),

        sa.Column("role", sa.String(length=50), nullable=False),

        sa.Column("is_active", sa.Boolean(), default=True),

        sa.Column("is_verified", sa.Boolean(), default=False),

        sa.Column("is_superuser", sa.Boolean(), default=False),

        sa.Column("last_login", sa.DateTime(), nullable=True),

        sa.Column("created_at", sa.DateTime(), nullable=True),

        sa.Column("updated_at", sa.DateTime(), nullable=True),
    )

    op.create_index(
        "ix_users_id",
        "users",
        ["id"],
    )

    op.create_index(
        "ix_users_username",
        "users",
        ["username"],
        unique=True,
    )

    op.create_index(
        "ix_users_email",
        "users",
        ["email"],
        unique=True,
    )


def downgrade():
    op.drop_index("ix_users_email", table_name="users")
    op.drop_index("ix_users_username", table_name="users")
    op.drop_index("ix_users_id", table_name="users")

    op.drop_table("users")