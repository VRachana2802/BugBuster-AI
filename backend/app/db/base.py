from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


# Import models so Alembic / create_all can see them.
from app.models import execution, test_case, user  # noqa: E402,F401
