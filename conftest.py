import os
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import Base
from dotenv import load_dotenv


# 1. The Engine (Created once per test session)
@pytest.fixture(scope="session")
def engine():
    load_dotenv()
    engine = create_engine(os.getenv("TEST_DB_URL"))
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)


# 2. The Session (Created for EVERY test function)
@pytest.fixture(scope="function")
def db_session(engine):
    connection = engine.connect()
    transaction = connection.begin()
    session = Session(bind=connection)
    yield session
    session.close()
    transaction.rollback()
    connection.close()
