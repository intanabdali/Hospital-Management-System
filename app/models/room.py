from sqlalchemy import Column, Integer, String, Boolean, Numeric, DateTime, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    # UNIQUE -- দুইটা room এর নম্বর এক হতে পারবে না
    room_number = Column(String(20), unique=True, nullable=False)
    room_type = Column(String(20), nullable=False)
    floor = Column(Integer, nullable=True)
    daily_rate = Column(Numeric(10, 2), nullable=False)
    is_occupied = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        CheckConstraint("room_type IN ('General', 'Private', 'ICU', 'Deluxe')", name="check_room_type_valid"),
        CheckConstraint("daily_rate > 0", name="check_daily_rate_positive"),
    )

    admissions = relationship("Admission", back_populates="room")