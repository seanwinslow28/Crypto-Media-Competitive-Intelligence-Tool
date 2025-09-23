"""Initial database schema

Revision ID: 001
Revises:
Create Date: 2024-01-01 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('outlets',
        sa.Column('id', sa.String(50), nullable=False),
        sa.Column('name', sa.String(200), nullable=False),
        sa.Column('url', sa.String(500), nullable=False),
        sa.Column('feed_url', sa.String(500), nullable=True),
        sa.Column('sitemap_url', sa.String(500), nullable=True),
        sa.Column('robots_txt_url', sa.String(500), nullable=True),
        sa.Column('enabled', sa.Boolean(), nullable=False, default=True),
        sa.Column('robots_rules', sa.Text(), nullable=True),
        sa.Column('last_fetched', sa.DateTime(), nullable=True),
        sa.Column('etag', sa.String(200), nullable=True),
        sa.Column('last_modified', sa.String(200), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('name')
    )
    op.create_index('ix_outlets_name', 'outlets', ['name'])

    op.create_table('articles',
        sa.Column('id', sa.String(50), nullable=False),
        sa.Column('outlet_id', sa.String(50), nullable=False),
        sa.Column('url', sa.String(1000), nullable=False),
        sa.Column('url_hash', sa.String(64), nullable=False),
        sa.Column('title', sa.String(500), nullable=False),
        sa.Column('author', sa.String(200), nullable=True),
        sa.Column('published_at', sa.DateTime(), nullable=False),
        sa.Column('summary', sa.Text(), nullable=True),
        sa.Column('content_snippet', sa.Text(), nullable=True),
        sa.Column('topics', sa.JSON(), nullable=True),
        sa.Column('social_metrics', sa.JSON(), nullable=True),
        sa.Column('ingested_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['outlet_id'], ['outlets.id'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('url_hash')
    )
    op.create_index('ix_articles_outlet_published', 'articles', ['outlet_id', 'published_at'])
    op.create_index('ix_articles_published_at', 'articles', ['published_at'])
    op.create_index('ix_articles_url_hash', 'articles', ['url_hash'])

    op.create_table('daily_metrics',
        sa.Column('id', sa.String(50), nullable=False),
        sa.Column('outlet_id', sa.String(50), nullable=False),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('article_count', sa.Integer(), nullable=True),
        sa.Column('topic_counts', sa.JSON(), nullable=True),
        sa.Column('avg_article_length', sa.Integer(), nullable=True),
        sa.Column('total_social_engagement', sa.Integer(), nullable=True),
        sa.Column('calculated_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['outlet_id'], ['outlets.id'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('outlet_id', 'date', name='uq_outlet_date')
    )
    op.create_index('ix_daily_metrics_date', 'daily_metrics', ['date'])

    op.create_table('topic_metrics',
        sa.Column('id', sa.String(50), nullable=False),
        sa.Column('topic', sa.String(100), nullable=False),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('total_articles', sa.Integer(), nullable=True),
        sa.Column('outlet_breakdown', sa.JSON(), nullable=True),
        sa.Column('share_of_voice', sa.JSON(), nullable=True),
        sa.Column('trending_score', sa.Float(), nullable=True),
        sa.Column('calculated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('topic', 'date', name='uq_topic_date')
    )
    op.create_index('ix_topic_metrics_date', 'topic_metrics', ['date'])
    op.create_index('ix_topic_metrics_topic', 'topic_metrics', ['topic'])


def downgrade() -> None:
    op.drop_index('ix_topic_metrics_topic', table_name='topic_metrics')
    op.drop_index('ix_topic_metrics_date', table_name='topic_metrics')
    op.drop_table('topic_metrics')

    op.drop_index('ix_daily_metrics_date', table_name='daily_metrics')
    op.drop_table('daily_metrics')

    op.drop_index('ix_articles_url_hash', table_name='articles')
    op.drop_index('ix_articles_published_at', table_name='articles')
    op.drop_index('ix_articles_outlet_published', table_name='articles')
    op.drop_table('articles')

    op.drop_index('ix_outlets_name', table_name='outlets')
    op.drop_table('outlets')