"""roles data

Revision ID: 003
Revises: 002
Create Date: 2026-03-25 22:16:57.688638

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = '003'
down_revision: Union[str, Sequence[str], None] = '002'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    roles = sa.table(
        'roles',
        sa.column('id', sa.Integer),
        sa.column('code', sa.String),
        sa.column('name', sa.String),
    )

    op.bulk_insert(
        roles,
        [
            {'id': 1, 'code': 'customer', 'name': 'Заказчик'},
            {'id': 2, 'code': 'workshop_manager', 'name': 'Менеджер по закупкам'},
            {'id': 3, 'code': 'owner', 'name': 'Директор'},
            {'id': 4, 'code': 'client_manager', 'name': 'Менеджер по работе с клиентами'},
        ],
    )


def downgrade() -> None:
    op.execute('DELETE FROM roles')
