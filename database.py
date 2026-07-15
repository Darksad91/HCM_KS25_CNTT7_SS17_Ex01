from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATA_URL = "mysql+pymysql://root:abc123@localhost/supply_chain_db"

engine = create_engine(DATA_URL)

LocalSession = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base = declarative_base()

def get_db():
    try:
        db = LocalSession()
        yield db
    finally:
        db.close()