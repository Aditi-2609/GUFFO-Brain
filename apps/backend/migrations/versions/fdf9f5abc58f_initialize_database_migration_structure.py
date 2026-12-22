
from collections.abc import Sequence
"""initialize database migration structure

Revision ID: fdf9f5abc58f
Revises:
Create Date: 2026-12-22 00:15:04.773807

"""
# revision identifiers, used by Alembic.
revision: str = 'fdf9f5abc58f'
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
