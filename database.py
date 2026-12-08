import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(
    DATABASE_URL.replace(
        "postgresql+psycopg://",
        "postgresql+psycopg2://"
    )
)

session = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)