from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

DATABASE_URL=f"postgresql://{settings.DB_USER}:{settings.DB_PASS}@localhost:5432/Practice"

engine=create_engine(DATABASE_URL)
SessionLocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)

base=declarative_base()

def get_db():
    db=SessionLocal()
    try:
        yield(db)
    finally:
        db.close()