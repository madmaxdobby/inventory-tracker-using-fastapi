import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is missing")


DATABASE_URL = DATABASE_URL.replace(
    "postgresql+psycopg://",
    "postgresql+psycopg2://"
)

engine = create_engine(DATABASE_URL)

session = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)