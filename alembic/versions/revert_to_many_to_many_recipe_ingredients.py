
"""Revert to many-to-many relationship for RecipeIngredients

Revision ID: revert_many_to_many
Revises: update_food_model_api_compatibility
Create Date: 2024-01-15 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'revert_many_to_many'
down_revision = 'update_food_model_api_compatibility'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Revert to many-to-many relationship for RecipeIngredients."""
    
    # The RecipeIngredient table already exists as a proper association table
    # No structural changes needed to the table itself
    # The changes are primarily in the relationships which are handled by the ORM
    pass


def downgrade() -> None:
    """Downgrade from many-to-many relationship."""
    
    # No structural database changes to revert
    pass
