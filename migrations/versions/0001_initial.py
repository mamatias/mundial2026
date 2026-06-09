"""Initial database schema

Revision ID: 0001_initial
Revises: 
Create Date: 2026-06-08 00:00:00.000000
"""

from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column("username", sa.String(length=100), nullable=False, unique=True),
        sa.Column("pwd", sa.String(length=255), nullable=False),
        sa.Column("display_name", sa.String(length=200), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("NOW()")),
    )

    op.create_table(
        "encounters",
        sa.Column("id", sa.String(length=100), primary_key=True, nullable=False),
        sa.Column("round_name", sa.String(length=100), nullable=False),
        sa.Column("round_num", sa.Integer(), nullable=True),
        sa.Column("match_date", sa.Date(), nullable=False),
        sa.Column("match_time", sa.String(length=50), nullable=True),
        sa.Column("team_local", sa.String(length=100), nullable=False),
        sa.Column("team_visitor", sa.String(length=100), nullable=False),
        sa.Column("group_code", sa.String(length=20), nullable=True),
        sa.Column("venue", sa.String(length=200), nullable=True),
        sa.Column("local_goals", sa.Integer(), nullable=True),
        sa.Column("visitor_goals", sa.Integer(), nullable=True),
        sa.Column("actual_result", sa.String(length=10), nullable=True),
        sa.Column("actual_classified", sa.String(length=10), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("NOW()")),
    )

    op.create_table(
        "predictions",
        sa.Column("id", sa.BigInteger(), primary_key=True, nullable=False),
        sa.Column("user_id", sa.UUID(as_uuid=True), nullable=False),
        sa.Column("encounter_id", sa.String(length=100), nullable=False),
        sa.Column("predicted_local_goals", sa.Integer(), nullable=True),
        sa.Column("predicted_visitor_goals", sa.Integer(), nullable=True),
        sa.Column("predicted_result", sa.String(length=10), nullable=True),
        sa.Column("predicted_classified", sa.String(length=10), nullable=True),
        sa.Column("awarded_points", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("NOW()")),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["encounter_id"], ["encounters.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("user_id", "encounter_id", name="uq_user_encounter"),
    )


def downgrade() -> None:
    op.drop_table("predictions")
    op.drop_table("encounters")
    op.drop_table("users")
