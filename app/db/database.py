from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

# define base
class Base(DeclarativeBase):
    pass

# database engine
engine = create_engine(settings.DATABASE_URL, echo=True)

# session factory
Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = Sessionlocal()
    try: 
        yield db
    finally: 
        db.close()




