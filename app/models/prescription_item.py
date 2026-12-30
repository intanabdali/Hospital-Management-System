from sqlalchemy import Column, Integer, String, ForeignKey, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base

class PrescriptionItem(Base):
    """
    Junction table: Prescription (1) <-> Medicine (many)
    এইটা না থাকলে একটা prescription এ শুধু একটা medicine কলাম রাখতে হতো,
    যেটা normalization নিয়ম ভাঙত (repeating groups) -- তাই এই আলাদা টেবিল।
    """
    __tablename__ = "prescription_items"

    id = Column(Integer, primary_key=True, index=True)
    prescription_id = Column(Integer, ForeignKey("prescriptions.id"), nullable=False)
    medicine_id = Column(Integer, ForeignKey("medicines.id"), nullable=False)

    dosage = Column(String(100), nullable=False)   # যেমন: "1 tablet twice daily"
    duration = Column(String(100), nullable=True)   # যেমন: "7 days"
    quantity = Column(Integer, nullable=False, default=1)

    __table_args__ = (
        CheckConstraint("quantity > 0", name="check_quantity_positive"),
        # একই prescription এ একই medicine দুইবার add করা যাবে না
        UniqueConstraint("prescription_id", "medicine_id", name="unique_medicine_per_prescription"),
    )

    prescription = relationship("Prescription", back_populates="items")
    medicine = relationship("Medicine", back_populates="prescription_items")