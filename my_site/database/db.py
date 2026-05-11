from sqlalchemy.orm import Session, DeclarativeBase, sessionmaker
from sqlalchemy import create_engine

DB_URL = 'postgresql://postgres:admin@localhost/booking_ii29_fast'
#DB_URL = 'postgresql://postgres:postgres@fast_db/postgres'

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()