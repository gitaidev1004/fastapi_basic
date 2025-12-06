
from logging.config import fileConfig
import os
import sys
from sqlalchemy import pool
from sqlalchemy.engine import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine
from alembic import context
from dotenv import load_dotenv
load_dotenv()

config = context.config
fileConfig(config.config_file_name)

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app.models import Base

target_metadata = Base.metadata
DATABASE_URL = os.getenv("DATABASE_URL")

def run_migrations_offline():
    context.configure(
        url=DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True
    )
    with context.begin_transaction():
        context.run_migrations()

def do_run_migrations(connection):
    context.configure(connection=connection, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()

import asyncio

async def run_async_migrations():
    connectable = create_async_engine(DATABASE_URL, poolclass=pool.NullPool)
    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

def run_migrations_online():
    try:
        asyncio.run(run_async_migrations())
    except:
        sync_url = DATABASE_URL.replace("+asyncpg", "")
        engine = create_engine(sync_url)
        with engine.connect() as conn:
            do_run_migrations(conn)

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
