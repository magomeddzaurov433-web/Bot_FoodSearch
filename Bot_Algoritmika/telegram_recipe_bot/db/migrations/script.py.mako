"""${message}"""

revision = ${repr(up_revision)}
down_revision = ${repr(down_revision)}
branch_labels = ${repr(branch_labels)}
depends_on = ${repr(depends_on)}

from alembic import op
import sqlalchemy as sa


class Migration:
    @classmethod
    def upgrade(cls) -> None:
        ${upgrades if upgrades else "pass"}

    @classmethod
    def downgrade(cls) -> None:
        ${downgrades if downgrades else "pass"}


upgrade = Migration.upgrade
downgrade = Migration.downgrade
