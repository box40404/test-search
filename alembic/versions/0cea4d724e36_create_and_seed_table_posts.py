"""create and seed table posts

Revision ID: 0cea4d724e36
Revises: 
Create Date: 2026-07-03 19:41:00.470803

"""
import csv
from datetime import datetime
from typing import Sequence, Union
from pathlib import Path

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0cea4d724e36'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "posts.csv"

def upgrade() -> None:
    """Upgrade schema."""
    posts_table = op.create_table(
        'posts',
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("text", sa.Text),
        sa.Column('created_date', sa.DateTime),
        sa.Column("rubrics", sa.String(255))
    )

    rows = []
    with open(FILE_PATH, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["created_date"] = datetime.fromisoformat(row["created_date"])
            rows.append(row)

    op.bulk_insert(posts_table, rows)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('posts')
