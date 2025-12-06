from alembic import context
from app.models import Base
from app.config import settings
config = context.config
config.set_main_option('sqlalchemy.url', settings.DATABASE_URL)
target_metadata = Base.metadata
