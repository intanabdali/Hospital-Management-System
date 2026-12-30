from sqlalchemy import Column, Integer, String, Numeric, DateTime, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Medicine(Base):
    __tablename__ = "medicines"

    id = Column(Integer, primary_key=True, index=True)
    # UNIQUE -- একই নামের medicine বারবার ডুপ্লিকেট থাকবে না (master data)
    name = Column(String(150), unique=True, nullable=False)
    generic_name = Column(String(150), nullable=True)
    unit_price = Column(Numeric(10, 2), nullable=False)
    stock_quantity = Column(Integer, nullable=False, default=0)
    manufacturer = Column(String(150), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        CheckConstraint("unit_price > 0", name="check_unit_price_positive"),
        CheckConstraint("stock_quantity >= 0", name="check_stock_non_negative"),
    )

    prescription_items = relationship("PrescriptionItem", back_populates="medicine")