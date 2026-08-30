from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# --------------------------------------------------
# Database location
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

DATABASE_DIR = BASE_DIR / "data" / "database"

DATABASE_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


DATABASE_URL = (
    f"sqlite:///{DATABASE_DIR / 'sitops.db'}"
)


# --------------------------------------------------
# Database engine
# --------------------------------------------------

engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False
    },
)


# --------------------------------------------------
# Session
# --------------------------------------------------

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# --------------------------------------------------
# Base model
# --------------------------------------------------

Base = declarative_base()