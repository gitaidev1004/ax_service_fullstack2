"""add watchlist unique

Revision ID: c3d4e5f6a7b8
Revises: b2c3d4e5f6a7
"""

from alembic import op

revision = "c3d4e5f6a7b8"
down_revision = "b2c3d4e5f6a7"


def upgrade() -> None:
    op.create_unique_constraint(
        "uq_watchlists_member_item", "watchlists", ["member_id", "item_id"]
    )


def downgrade() -> None:
    op.drop_constraint("uq_watchlists_member_item", "watchlists", type_="unique")
