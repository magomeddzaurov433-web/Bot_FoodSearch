from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

from db.base import Base
from db.models.recipe import Recipe  # noqa: F401

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


class AlembicEnvironment:
    """Инкапсулирует сценарии запуска миграций в online/offline режимах."""

    @classmethod
    def run_migrations_offline(cls) -> None:
        """Применяет миграции без подключения к базе (генерация SQL)."""
        url = config.get_main_option("sqlalchemy.url")
        context.configure(
            url=url,
            target_metadata=target_metadata,
            literal_binds=True,
            dialect_opts={"paramstyle": "named"},
        )

        with context.begin_transaction():
            context.run_migrations()

    @classmethod
    def run_migrations_online(cls) -> None:
        """Применяет миграции через live-подключение к базе данных."""
        connectable = engine_from_config(
            config.get_section(config.config_ini_section, {}),
            prefix="sqlalchemy.",
            poolclass=pool.NullPool,
        )

        with connectable.connect() as connection:
            context.configure(connection=connection, target_metadata=target_metadata)

            with context.begin_transaction():
                context.run_migrations()


if context.is_offline_mode():
    AlembicEnvironment.run_migrations_offline()
else:
    AlembicEnvironment.run_migrations_online()
