"""Initial migration

Revision ID: b7ee1fcb3d90
Revises: 56cdcd1fee6e
Create Date: 2026-07-27 18:16:40.566603

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b7ee1fcb3d90'
down_revision: Union[str, Sequence[str], None] = '56cdcd1fee6e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
