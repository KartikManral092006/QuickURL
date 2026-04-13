"""initial schema

Revision ID: 20260413_01
Revises:
Create Date: 2026-04-13 00:00:00.000000
"""

from alembic import op
import sqlalchemy as sa


revision = "20260413_01"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "urls",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("long_url", sa.Text(), nullable=False),
        sa.Column("short_code", sa.String(length=32), nullable=False),
        sa.Column("created_by", sa.String(length=255), nullable=False),
        sa.Column("is_custom", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("short_code", name="uq_urls_short_code"),
    )
    op.create_index("ix_urls_short_code", "urls", ["short_code"], unique=False)
    op.create_index("ix_urls_created_by", "urls", ["created_by"], unique=False)
    op.create_index("ix_urls_short_code_active", "urls", ["short_code", "is_active"], unique=False)

    op.create_table(
        "analytics",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("url_id", sa.Integer(), nullable=False),
        sa.Column("ip_address", sa.String(length=64), nullable=True),
        sa.Column("browser", sa.String(length=256), nullable=True),
        sa.Column("user_agent", sa.String(length=1024), nullable=True),
        sa.Column("timestamp", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["url_id"], ["urls.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_analytics_url_id", "analytics", ["url_id"], unique=False)
    op.create_index("ix_analytics_url_timestamp", "analytics", ["url_id", "timestamp"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_analytics_url_timestamp", table_name="analytics")
    op.drop_index("ix_analytics_url_id", table_name="analytics")
    op.drop_table("analytics")

    op.drop_index("ix_urls_short_code_active", table_name="urls")
    op.drop_index("ix_urls_created_by", table_name="urls")
    op.drop_index("ix_urls_short_code", table_name="urls")
    op.drop_table("urls")
