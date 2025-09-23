"""Seed initial outlets

Revision ID: 002
Revises: 001
Create Date: 2024-01-01 00:00:01.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from datetime import datetime


revision: str = '002'
down_revision: Union[str, None] = '001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    outlets_table = sa.table('outlets',
        sa.column('id', sa.String),
        sa.column('name', sa.String),
        sa.column('url', sa.String),
        sa.column('feed_url', sa.String),
        sa.column('sitemap_url', sa.String),
        sa.column('enabled', sa.Boolean),
        sa.column('created_at', sa.DateTime),
    )

    op.bulk_insert(outlets_table,
        [
            {
                'id': 'the-block',
                'name': 'The Block',
                'url': 'https://www.theblock.co',
                'feed_url': 'https://www.theblock.co/rss',
                'sitemap_url': 'https://www.theblock.co/sitemap.xml',
                'enabled': True,
                'created_at': datetime.utcnow()
            },
            {
                'id': 'blockworks',
                'name': 'Blockworks',
                'url': 'https://blockworks.co',
                'feed_url': 'https://blockworks.co/feed',
                'sitemap_url': 'https://blockworks.co/sitemap.xml',
                'enabled': True,
                'created_at': datetime.utcnow()
            },
            {
                'id': 'dl-news',
                'name': 'DL News',
                'url': 'https://dlnews.com',
                'feed_url': 'https://dlnews.com/rss',
                'sitemap_url': 'https://dlnews.com/sitemap.xml',
                'enabled': True,
                'created_at': datetime.utcnow()
            },
            {
                'id': 'decrypt',
                'name': 'Decrypt',
                'url': 'https://decrypt.co',
                'feed_url': 'https://decrypt.co/feed',
                'sitemap_url': 'https://decrypt.co/news-sitemap.xml',
                'enabled': True,
                'created_at': datetime.utcnow()
            },
            {
                'id': 'the-defiant',
                'name': 'The Defiant',
                'url': 'https://thedefiant.io',
                'feed_url': 'https://thedefiant.io/feed',
                'sitemap_url': 'https://thedefiant.io/sitemap.xml',
                'enabled': True,
                'created_at': datetime.utcnow()
            }
        ]
    )


def downgrade() -> None:
    op.execute("DELETE FROM outlets WHERE id IN ('the-block', 'blockworks', 'dl-news', 'decrypt', 'the-defiant')")