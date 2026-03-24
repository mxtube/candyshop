"""init

Revision ID: 000
Revises:
Create Date: 2026-03-24 21:56:07.798042

"""

from typing import Sequence, Union

revision: str = "000"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
