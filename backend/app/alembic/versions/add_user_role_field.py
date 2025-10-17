"""
Add role field to user table for RBAC
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'add_user_role_field'
down_revision = 'd98dd8ec85a3'
branch_labels = None
depends_on = None

def upgrade():
    op.add_column('user', sa.Column('role', sa.String(length=20), nullable=False, server_default='member'))


def downgrade():
    op.drop_column('user', 'role')
