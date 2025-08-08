
"""Update Food model for Edamam and FatSecret API compatibility

Revision ID: update_food_model_api_compatibility  
Revises: remove_fdc_fields
Create Date: 2024-12-19 13:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = 'update_food_model_api_compatibility'
down_revision: Union[str, None] = 'remove_fdc_fields'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Update Food table for API compatibility."""
    
    # Remove old open_food_facts_id column
    op.drop_column('FoodItem', 'open_food_facts_id')
    
    # Add new API identifier columns
    op.add_column('FoodItem', sa.Column('edamam_food_id', sa.String(length=100), nullable=True))
    op.add_column('FoodItem', sa.Column('fat_secret_food_id', sa.String(length=50), nullable=True))
    op.add_column('FoodItem', sa.Column('food_type', sa.String(length=50), nullable=True))
    op.add_column('FoodItem', sa.Column('food_category', sa.String(length=100), nullable=True))
    
    # Add Edamam specific fields
    op.add_column('FoodItem', sa.Column('edamam_uri', sa.String(length=300), nullable=True))
    op.add_column('FoodItem', sa.Column('edamam_measure_label', sa.String(length=100), nullable=True))
    op.add_column('FoodItem', sa.Column('edamam_measure_weight', sa.Float(precision=2), nullable=True))
    
    # Add extended nutritional information
    op.add_column('FoodItem', sa.Column('fiber_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('sugar_per_100g', sa.Float(precision=2), nullable=True))
    
    # Add fat breakdown
    op.add_column('FoodItem', sa.Column('saturated_fat_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('monounsaturated_fat_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('polyunsaturated_fat_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('trans_fat_per_100g', sa.Float(precision=2), nullable=True))
    
    # Add minerals
    op.add_column('FoodItem', sa.Column('sodium_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('potassium_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('calcium_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('iron_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('magnesium_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('phosphorus_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('zinc_per_100g', sa.Float(precision=2), nullable=True))
    
    # Add vitamins
    op.add_column('FoodItem', sa.Column('vitamin_a_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('vitamin_c_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('vitamin_d_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('vitamin_e_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('vitamin_k_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('vitamin_b6_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('vitamin_b12_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('folate_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('niacin_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('riboflavin_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('thiamin_per_100g', sa.Float(precision=2), nullable=True))
    
    # Add additional nutritional data
    op.add_column('FoodItem', sa.Column('cholesterol_per_100g', sa.Float(precision=2), nullable=True))
    op.add_column('FoodItem', sa.Column('caffeine_per_100g', sa.Float(precision=2), nullable=True))
    
    # Add serving information
    op.add_column('FoodItem', sa.Column('serving_description', sa.String(length=200), nullable=True))
    
    # Add food properties
    op.add_column('FoodItem', sa.Column('is_liquid', sa.Boolean(), nullable=True, default=False))
    
    # Add labels (as text fields for JSON storage)
    op.add_column('FoodItem', sa.Column('diet_labels', sa.Text(), nullable=True))
    op.add_column('FoodItem', sa.Column('health_labels', sa.Text(), nullable=True))
    op.add_column('FoodItem', sa.Column('cautions', sa.Text(), nullable=True))
    
    # Add image URLs
    op.add_column('FoodItem', sa.Column('image_url', sa.String(length=500), nullable=True))
    op.add_column('FoodItem', sa.Column('thumbnail_url', sa.String(length=500), nullable=True))
    
    # Add raw API data field
    op.add_column('FoodItem', sa.Column('raw_api_data', sa.Text(), nullable=True))
    
    # Update source enum to include new API sources
    op.execute("ALTER TYPE source_type_enum RENAME TO source_type_enum_old")
    op.execute("CREATE TYPE source_type_enum AS ENUM ('EDAMAM', 'FAT_SECRET', 'GENERIC', 'USER_ADDED')")
    op.execute("ALTER TABLE \"FoodItem\" ALTER COLUMN source TYPE source_type_enum USING source::text::source_type_enum")
    op.execute("DROP TYPE source_type_enum_old")
    
    # Create Recipe table
    op.create_table('Recipe',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('edamam_uri', sa.String(length=300), nullable=True),
        sa.Column('fat_secret_recipe_id', sa.String(length=50), nullable=True),
        sa.Column('name', sa.String(length=200), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('source', sa.String(length=200), nullable=True),
        sa.Column('url', sa.String(length=500), nullable=True),
        sa.Column('yield_servings', sa.Integer(), nullable=True),
        sa.Column('total_time_minutes', sa.Float(precision=2), nullable=True),
        sa.Column('prep_time_minutes', sa.Float(precision=2), nullable=True),
        sa.Column('cook_time_minutes', sa.Float(precision=2), nullable=True),
        sa.Column('cuisine_types', sa.Text(), nullable=True),
        sa.Column('meal_types', sa.Text(), nullable=True),
        sa.Column('dish_types', sa.Text(), nullable=True),
        sa.Column('diet_labels', sa.Text(), nullable=True),
        sa.Column('health_labels', sa.Text(), nullable=True),
        sa.Column('cautions', sa.Text(), nullable=True),
        sa.Column('total_calories', sa.Float(precision=2), nullable=True),
        sa.Column('total_weight_g', sa.Float(precision=2), nullable=True),
        sa.Column('calories_per_serving', sa.Float(precision=2), nullable=True),
        sa.Column('protein_per_serving', sa.Float(precision=2), nullable=True),
        sa.Column('carbs_per_serving', sa.Float(precision=2), nullable=True),
        sa.Column('fat_per_serving', sa.Float(precision=2), nullable=True),
        sa.Column('fiber_per_serving', sa.Float(precision=2), nullable=True),
        sa.Column('sugar_per_serving', sa.Float(precision=2), nullable=True),
        sa.Column('sodium_per_serving', sa.Float(precision=2), nullable=True),
        sa.Column('ingredient_lines', sa.Text(), nullable=True),
        sa.Column('instructions', sa.Text(), nullable=True),
        sa.Column('image_url', sa.String(length=500), nullable=True),
        sa.Column('thumbnail_url', sa.String(length=500), nullable=True),
        sa.Column('api_source', sa.Enum('EDAMAM', 'FAT_SECRET', 'GENERIC', 'USER_ADDED', name='source_type_enum'), nullable=False),
        sa.Column('raw_api_data', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Add recipe_id to MealPlan table
    op.add_column('MealPlan', sa.Column('recipe_id', sa.Integer(), nullable=True))
    op.add_column('MealPlan', sa.Column('serving_multiplier', sa.Float(precision=2), nullable=True, default=1.0))
    op.add_column('MealPlan', sa.Column('logged_fiber_g', sa.Float(precision=2), nullable=True))
    op.add_column('MealPlan', sa.Column('logged_sugar_g', sa.Float(precision=2), nullable=True))
    op.add_column('MealPlan', sa.Column('logged_sodium_mg', sa.Float(precision=2), nullable=True))
    
    # Add foreign key constraint for recipe
    op.create_foreign_key('fk_mealplan_recipe', 'MealPlan', 'Recipe', ['recipe_id'], ['id'], ondelete='CASCADE')


def downgrade() -> None:
    """Revert Food table changes."""
    
    # Drop Recipe table and related columns
    op.drop_constraint('fk_mealplan_recipe', 'MealPlan', type_='foreignkey')
    op.drop_column('MealPlan', 'recipe_id')
    op.drop_column('MealPlan', 'serving_multiplier')
    op.drop_column('MealPlan', 'logged_fiber_g')
    op.drop_column('MealPlan', 'logged_sugar_g')
    op.drop_column('MealPlan', 'logged_sodium_mg')
    op.drop_table('Recipe')
    
    # Remove new columns from FoodItem
    columns_to_remove = [
        'edamam_food_id', 'fat_secret_food_id', 'food_type', 'food_category',
        'edamam_uri', 'edamam_measure_label', 'edamam_measure_weight',
        'fiber_per_100g', 'sugar_per_100g', 'saturated_fat_per_100g',
        'monounsaturated_fat_per_100g', 'polyunsaturated_fat_per_100g', 'trans_fat_per_100g',
        'sodium_per_100g', 'potassium_per_100g', 'calcium_per_100g', 'iron_per_100g',
        'magnesium_per_100g', 'phosphorus_per_100g', 'zinc_per_100g',
        'vitamin_a_per_100g', 'vitamin_c_per_100g', 'vitamin_d_per_100g',
        'vitamin_e_per_100g', 'vitamin_k_per_100g', 'vitamin_b6_per_100g',
        'vitamin_b12_per_100g', 'folate_per_100g', 'niacin_per_100g',
        'riboflavin_per_100g', 'thiamin_per_100g', 'cholesterol_per_100g',
        'caffeine_per_100g', 'serving_description', 'is_liquid',
        'diet_labels', 'health_labels', 'cautions', 'image_url',
        'thumbnail_url', 'raw_api_data'
    ]
    
    for column in columns_to_remove:
        op.drop_column('FoodItem', column)
    
    # Restore old source enum
    op.execute("ALTER TYPE source_type_enum RENAME TO source_type_enum_old")
    op.execute("CREATE TYPE source_type_enum AS ENUM ('OPEN_FOOD_FACTS', 'GENERIC', 'USER_ADDED')")
    op.execute("ALTER TABLE \"FoodItem\" ALTER COLUMN source TYPE source_type_enum USING source::text::source_type_enum")
    op.execute("DROP TYPE source_type_enum_old")
    
    # Restore open_food_facts_id column
    op.add_column('FoodItem', sa.Column('open_food_facts_id', sa.String(length=30), nullable=True))
