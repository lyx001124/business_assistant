"""Add optional users and session ownership for existing installations."""
from alembic import op
import sqlalchemy as sa


revision = "0002_users_and_session_ownership"
down_revision = "0001_chat_tables"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    tables = set(inspector.get_table_names())
    if "users" not in tables:
        op.create_table(
            "users",
            sa.Column("id", sa.String(36), primary_key=True),
            sa.Column("email", sa.String(255), nullable=False, unique=True),
            sa.Column("password_hash", sa.String(255), nullable=False),
            sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
            sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
        )
    session_columns = {column["name"] for column in inspector.get_columns("sessions")}
    if "user_id" not in session_columns:
        op.add_column("sessions", sa.Column("user_id", sa.String(36), nullable=True))
        op.create_foreign_key("fk_sessions_user", "sessions", "users", ["user_id"], ["id"], ondelete="SET NULL")
    indexes = {index["name"] for index in inspector.get_indexes("sessions")}
    if "ix_sessions_user_updated" not in indexes:
        op.create_index("ix_sessions_user_updated", "sessions", ["user_id", "updated_at"])


def downgrade() -> None:
    op.drop_index("ix_sessions_user_updated", table_name="sessions")
    op.drop_constraint("fk_sessions_user", "sessions", type_="foreignkey")
    op.drop_column("sessions", "user_id")
    op.drop_table("users")
