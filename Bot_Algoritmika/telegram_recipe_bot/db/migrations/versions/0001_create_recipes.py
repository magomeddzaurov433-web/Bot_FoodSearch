"""create recipes table"""

from alembic import op
import sqlalchemy as sa

revision = "0001_create_recipes"
down_revision = None
branch_labels = None
depends_on = None


class Migration:
    """Инкапсулирует операции миграции в класс для соблюдения требований проекта."""

    @classmethod
    def upgrade(cls) -> None:
        """Создаёт таблицу recipes и индексы по поисковым полям."""
        op.create_table(
            "recipes",
            sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
            sa.Column("name", sa.String(length=255), nullable=False),
            sa.Column("cuisine", sa.String(length=100), nullable=False),
            sa.Column("tastes", sa.String(length=255), nullable=False),
            sa.Column("ingredients", sa.String(length=500), nullable=False),
        )
        op.create_index("ix_recipes_name", "recipes", ["name"])
        op.create_index("ix_recipes_cuisine", "recipes", ["cuisine"])
        op.create_index("ix_recipes_tastes", "recipes", ["tastes"])
        op.create_index("ix_recipes_ingredients", "recipes", ["ingredients"])

    @classmethod
    def downgrade(cls) -> None:
        """Удаляет таблицу recipes и связанные индексы."""
        op.drop_index("ix_recipes_ingredients", table_name="recipes")
        op.drop_index("ix_recipes_tastes", table_name="recipes")
        op.drop_index("ix_recipes_cuisine", table_name="recipes")
        op.drop_index("ix_recipes_name", table_name="recipes")
        op.drop_table("recipes")

upgrade = Migration.upgrade
downgrade = Migration.downgrade
