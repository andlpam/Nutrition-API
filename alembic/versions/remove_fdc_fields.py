
"""Remove FDC-related fields

Revision ID: remove_fdc_fields
Revises: 45db3740ef05
Create Date: 2024-12-19 12:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'remove_fdc_fields'
down_revision: Union[str, None] = '45db3740ef05'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Remove FDC-related fields."""
    # Remove fdc_id column from FoodItem table
    op.drop_column('FoodItem', 'fdc_id')
    
    # Update the source enum to remove FOOD_DATA_CENTRAL
    op.execute("ALTER TYPE source_type_enum RENAME TO source_type_enum_old")
    op.execute("CREATE TYPE source_type_enum AS ENUM ('OPEN_FOOD_FACTS', 'GENERIC', 'USER_ADDED')")
    op.execute("ALTER TABLE \"FoodItem\" ALTER COLUMN source TYPE source_type_enum USING source::text::source_type_enum")
    op.execute("DROP TYPE source_type_enum_old")


def downgrade() -> None:
    """Restore FDC-related fields."""
    # Add back fdc_id column
    op.add_column('FoodItem', sa.Column('fdc_id', sa.String(length=30), nullable=True))
    
    # Restore the original source enum
    op.execute("ALTER TYPE source_type_enum RENAME TO source_type_enum_old")
    op.execute("CREATE TYPE source_type_enum AS ENUM ('FOOD_DATA_CENTRAL', 'OPEN_FOOD_FACTS', 'GENERIC', 'USER_ADDED')")
    op.execute("ALTER TABLE \"FoodItem\" ALTER COLUMN source TYPE source_type_enum USING source::text::source_type_enum")
    op.execute("DROP TYPE source_type_enum_old")
