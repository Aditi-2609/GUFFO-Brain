
"""create customers table and link conversations

Revision ID: b265177d53cd
Revises: 0bc5ef73ca46
Create Date: 2026-12-22 10:33:50.104110

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "b265177d53cd"
down_revision: str | Sequence[str] | None = "0bc5ef73ca46"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""

    # Create customers table
    op.create_table(
        "customers",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("external_reference", sa.String(length=255), nullable=True),
        sa.Column("name", sa.String(length=255), nullable=True),
        sa.Column("email", sa.String(length=255), nullable=True),
        sa.Column("phone", sa.String(length=32), nullable=True),
        sa.Column(
            "metadata",
            postgresql.JSONB(astext_type=sa.Text()),
            server_default=sa.text("'{}'::jsonb"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("external_reference"),
    )

    # Create indexes
    op.create_index(
        "ix_customers_email",
        "customers",
        ["email"],
        unique=False,
    )

    op.create_index(
        "ix_customers_phone",
        "customers",
        ["phone"],
        unique=False,
    )

    # Link conversations to customers
    op.create_foreign_key(
        "fk_conversations_customer_id_customers",
        "conversations",
        "customers",
        ["customer_id"],
        ["id"],
        ondelete="SET NULL",
    )


def downgrade() -> None:
    """Revert schema changes."""

    # Remove foreign key
    op.drop_constraint(
        "fk_conversations_customer_id_customers",
        "conversations",
        type_="foreignkey",
    )

    # Remove indexes
    op.drop_index(
        "ix_customers_phone",
        table_name="customers",
    )

    op.drop_index(
        "ix_customers_email",
        table_name="customers",
    )

    # Remove customers table
    op.drop_table("customers")
