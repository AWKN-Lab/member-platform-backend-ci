import os

from sqlalchemy import text

from app.db import engine


def test_database_reachable():
    with engine.connect() as conn:
        assert conn.execute(text("SELECT 1")).scalar() == 1


def test_migration_created_sample_table():
    with engine.connect() as conn:
        rows = conn.execute(
            text("SELECT count(*) FROM information_schema.tables WHERE table_name='sample_items'")
        ).scalar()
        assert rows == 1


def test_redis_env_configured():
    assert os.environ.get("REDIS_URL", "").startswith("redis://")
