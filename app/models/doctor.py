from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Numeric, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=True)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)

    full_name = Column(String(150), nullable=False)
    specialization = Column(String(100), nullable=False)
    # UNIQUE -- দুইজন ডাক্তারের license number এক হতে পারবে না
    license_number = Column(String(50), unique=True, nullable=False)
    phone = Column(String(20), nullable=True)
    consultation_fee = Column(Numeric(10, 2), nullable=False, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        # CHECK -- fee কখনো negative হতে পারবে না
        CheckConstraint("consultation_fee >= 0", name="check_consultation_fee_positive"),
    )

    user = relationship("User", back_populates="doctor_profile")
    department = relationship("Department", back_populates="doctors")
    appointments = relationship("Appointment", back_populates="doctor")
    admissions = relationship("Admission", back_populates="doctor")
    medical_records = relationship("MedicalRecord", back_populates="doctor")
    prescriptions = relationship("Prescription", back_populates="doctor")
    lab_test_orders = relationship("LabTestOrder", back_populates="doctor")