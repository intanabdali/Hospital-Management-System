from sqlalchemy import Column, Integer, ForeignKey, DateTime, Enum, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
from app.models.enums import AdmissionStatus

class Admission(Base):
    __tablename__ = "admissions"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    room_id = Column(Integer, ForeignKey("rooms.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)

    admission_date = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    discharge_date = Column(DateTime(timezone=True), nullable=True)
    status = Column(Enum(AdmissionStatus), nullable=False, default=AdmissionStatus.ADMITTED)

    __table_args__ = (
        # CHECK -- discharge_date থাকলে admission_date এর আগে হতে পারবে না
        CheckConstraint(
            "discharge_date IS NULL OR discharge_date >= admission_date",
            name="check_discharge_after_admission"
        ),
    )

    patient = relationship("Patient", back_populates="admissions")
    room = relationship("Room", back_populates="admissions")
    doctor = relationship("Doctor", back_populates="admissions")
    bills = relationship("Bill", back_populates="admission")