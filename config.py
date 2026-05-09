from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:wendy123@localhost:5432/prograex"

engine = create_engine(
    DATABASE_URL,
    connect_args={"options": "-csearch_path=superstore"},
    echo=False
)

Session = sessionmaker(bind=engine)
Base = declarative_base()