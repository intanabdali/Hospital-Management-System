from sqlalchemy import Column, Integer, ForeignKey, DateTime, Numeric, Enum, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
from app.models.enums import BillStatus

class Bill(Base):
    __tablename__ = "bills"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    appointment_id = Column(Integer, ForeignKey("appointments.id"), unique=True, nullable=True)
    admission_id = Column(Integer, ForeignKey("admissions.id"), nullable=True)

    total_amount = Column(Numeric(10, 2), nullable=False, default=0)
    paid_amount = Column(Numeric(10, 2), nullable=False, default=0)
    status = Column(Enum(BillStatus), nullable=False, default=BillStatus.UNPAID)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        CheckConstraint("total_amount >= 0", name="check_total_amount_non_negative"),
        CheckConstraint("paid_amount >= 0", name="check_paid_amount_non_negative"),
        CheckConstraint("paid_amount <= total_amount", name="check_paid_not_exceed_total"),
    )

    patient = relationship("Patient", back_populates="bills")
    appointment = relationship("Appointment", back_populates="bill")
    admission = relationship("Admission", back_populates="bills")
    items = relationship("BillItem", back_populates="bill", cascade="all, delete-orphan")