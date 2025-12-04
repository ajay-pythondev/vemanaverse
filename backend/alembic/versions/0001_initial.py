"""Initial schema

Revision ID: 0001_initial
Revises: 
Create Date: 2025-11-07

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0001_initial"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
  op.create_table(
    "categories",
    sa.Column("id", sa.String(length=36), nullable=False),
    sa.Column("slug", sa.String(length=100), nullable=False),
    sa.Column("name", sa.String(length=150), nullable=False),
    sa.Column("description", sa.String(length=500), nullable=True),
    sa.Column("theme", sa.String(length=50), nullable=False),
    sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=True),
    sa.PrimaryKeyConstraint("id"),
    sa.UniqueConstraint("slug")
  )
  op.create_index(op.f("ix_categories_slug"), "categories", ["slug"], unique=False)

  op.create_table(
    "users",
    sa.Column("id", sa.String(length=36), nullable=False),
    sa.Column("email", sa.String(length=255), nullable=True),
    sa.Column("display_name", sa.String(length=120), nullable=True),
    sa.Column("auth_provider", sa.String(length=50), nullable=False),
    sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    sa.PrimaryKeyConstraint("id"),
    sa.UniqueConstraint("email")
  )

  op.create_table(
    "quotes",
    sa.Column("id", sa.String(length=36), nullable=False),
    sa.Column("text", sa.Text(), nullable=False),
    sa.Column("language", sa.String(length=5), nullable=False),
    sa.Column("tone", sa.String(length=50), nullable=True),
    sa.Column("author", sa.String(length=100), nullable=True),
    sa.Column("source", sa.String(length=50), nullable=False),
    sa.Column("image_url", sa.String(length=500), nullable=True),
    sa.Column("category_id", sa.String(length=36), nullable=True),
    sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    sa.Column("created_by_id", sa.String(length=36), nullable=True),
    sa.ForeignKeyConstraint(["category_id"], ["categories.id"], ondelete="SET NULL"),
    sa.ForeignKeyConstraint(["created_by_id"], ["users.id"], ondelete="SET NULL"),
    sa.PrimaryKeyConstraint("id")
  )

  op.create_table(
    "images",
    sa.Column("id", sa.String(length=36), nullable=False),
    sa.Column("category_id", sa.String(length=36), nullable=True),
    sa.Column("quote_id", sa.String(length=36), nullable=True),
    sa.Column("prompt", sa.Text(), nullable=True),
    sa.Column("url", sa.String(length=500), nullable=False),
    sa.Column("provider", sa.String(length=50), nullable=False),
    sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    sa.ForeignKeyConstraint(["category_id"], ["categories.id"], ondelete="SET NULL"),
    sa.ForeignKeyConstraint(["quote_id"], ["quotes.id"], ondelete="SET NULL"),
    sa.PrimaryKeyConstraint("id")
  )


def downgrade() -> None:
  op.drop_table("images")
  op.drop_table("quotes")
  op.drop_table("users")
  op.drop_index(op.f("ix_categories_slug"), table_name="categories")
  op.drop_table("categories")

