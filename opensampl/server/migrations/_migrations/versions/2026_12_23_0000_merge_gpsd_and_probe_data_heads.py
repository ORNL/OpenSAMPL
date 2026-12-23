"""merge GPSD metadata and probe data type branches

Revision ID: f3a8c91d72e4
Revises: a7d91f3e62c4, b88042bae240
Create Date: 2026-12-23 00:00:00

"""

from typing import Sequence, Union


# revision identifiers, used by Alembic.
revision: str = "f3a8c91d72e4"
down_revision: Union[str, Sequence[str], None] = (
    "a7d91f3e62c4",
    "b88042bae240",
)
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Merge the two independent migration branches."""


def downgrade() -> None:
    """Restore the two branch heads without changing the schema."""
