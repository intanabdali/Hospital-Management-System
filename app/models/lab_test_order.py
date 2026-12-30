from sqlalchemy import Column, Integer, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
from app.models.enums import LabOrderStatus

class LabTestOrder(Base):
    __tablename__ = "lab_test_orders"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    lab_test_id = Column(Integer, ForeignKey("lab_tests.id"), nullable=False)

    ordered_date = Column(DateTime(timezone=True), server_default=func.now())
    result = Column(Text, nullable=True)
    result_date = Column(DateTime(timezone=True), nullable=True)
    status = Column(Enum(LabOrderStatus), nullable=False, default=LabOrderStatus.ORDERED)

    patient = relationship("Patient", back_populates="lab_test_orders")
    doctor = relationship("Doctor", back_populates="lab_test_orders")
    lab_test = relationship("LabTest", back_populates="orders")