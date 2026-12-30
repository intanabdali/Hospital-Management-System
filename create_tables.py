from app.database import Base, engine
from app import models  # সব model import করে Base.metadata এ register করাচ্ছি

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("সব ১৫টা টেবিল সফলভাবে তৈরি হয়েছে ✅")

if __name__ == "__main__":
    create_tables()