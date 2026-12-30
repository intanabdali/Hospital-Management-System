from sqlalchemy import Column, Integer, String, Numeric, Text, CheckConstraint
from sqlalchemy.orm import relationship
from app.database import Base

class LabTest(Base):
    __tablename__ = "lab_tests"

    id = Column(Integer, primary_key=True, index=True)
    # UNIQUE -- একই টেস্টের নাম বারবার থাকবে না (master data)
    test_name = Column(String(150), unique=True, nullable=False)
    test_code = Column(String(20), unique=True, nullable=True)
    price = Column(Numeric(10, 2), nullable=False)
    normal_range = Column(Text, nullable=True)

    __table_args__ = (
        CheckConstraint("price > 0", name="check_lab_test_price_positive"),
    )

    orders = relationship("LabTestOrder", back_populates="lab_test")