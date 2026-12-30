from collections.abc import Iterator
from contextlib import contextmanager

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

engine = create_engine("sqlite:///chat.db")


@contextmanager
def db_session() -> Iterator[Session]:
    session = Session(bind=engine)
    yield session
    session.close()
