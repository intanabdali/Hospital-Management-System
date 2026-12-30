from app.database import Base, engine
from app import models

def drop_tables():
    Base.metadata.drop_all(bind=engine)
    print("সব টেবিল ডিলিট করা হয়েছে (fresh Alembic migration এর জন্য) 🗑️")

if __name__ == "__main__":
    drop_tables()