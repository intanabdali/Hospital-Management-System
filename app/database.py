from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# Local PostgreSQL এর সাথে connection
engine = create_engine(settings.DATABASE_URL)

# প্রতিটা request এর জন্য আলাদা DB session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# সব model class এই Base থেকে inherit করবে (Level 2 এ দরকার হবে)
Base = declarative_base()

# FastAPI dependency — route গুলো এই function দিয়ে db session পাবে
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()