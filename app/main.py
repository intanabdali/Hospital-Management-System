from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.database import get_db

app = FastAPI(
    title="Hospital Management System",
    description="FastAPI + PostgreSQL powered hospital management system",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Hospital Management System API is running"}

# Database connection টেস্ট করার endpoint
@app.get("/health/db")
def check_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"database": "connected successfully"}