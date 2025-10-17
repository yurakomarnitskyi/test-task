"""
Merge multiple heads: 1a31ce608336 and add_user_role_field

Revision ID: merge_1a31ce608336_add_user_role_field
Revises: 1a31ce608336, add_user_role_field
Create Date: 2025-10-17 10:30:00.000000

"""
from alembic import op

# revision identifiers, used by Alembic.
revision = 'merge1a31c'  # short id (<=32 chars) to fit alembic_version.version_num
down_revision = ('1a31ce608336', 'add_user_role_field')
branch_labels = None
depends_on = None


def upgrade():
    # This is a merge revision that brings two heads together. No DB changes.
    pass


def downgrade():
    # No-op downgrade; splitting heads is not supported automatically.
    pass
