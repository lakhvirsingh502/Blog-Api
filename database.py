from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

Database_url = "sqlite:///./hub.db"
engine = create_engine(Database_url)
sessionlocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()