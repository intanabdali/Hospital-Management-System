from sqlalchemy import Column, Integer, String, Date, ForeignKey, DateTime, Text, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=True)

    full_name = Column(String(150), nullable=False)
    date_of_birth = Column(Date, nullable=True)
    gender = Column(String(10), nullable=True)
    blood_group = Column(String(5), nullable=True)
    phone = Column(String(20), nullable=True)
    address = Column(Text, nullable=True)
    emergency_contact = Column(String(20), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        # CHECK -- gender শুধু এই তিনটা মান নিতে পারবে
        CheckConstraint("gender IN ('Male', 'Female', 'Other')", name="check_gender_valid"),
    )

    user = relationship("User", back_populates="patient_profile")
    appointments = relationship("Appointment", back_populates="patient")
    admissions = relationship("Admission", back_populates="patient")
    medical_records = relationship("MedicalRecord", back_populates="patient")
    lab_test_orders = relationship("LabTestOrder", back_populates="patient")
    bills = relationship("Bill", back_populates="patient")