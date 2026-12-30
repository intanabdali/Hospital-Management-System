from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, CheckConstraint
from sqlalchemy.orm import relationship
from app.database import Base

class BillItem(Base):
    """
    Junction/detail table: একটা bill এ multiple charge line থাকতে পারে
    (consultation fee, medicine cost, lab test cost, room charge ইত্যাদি)।
    আলাদা আলাদা কলাম না বানিয়ে row হিসেবে রাখাই normalized approach।
    """
    __tablename__ = "bill_items"

    id = Column(Integer, primary_key=True, index=True)
    bill_id = Column(Integer, ForeignKey("bills.id"), nullable=False)
    item_description = Column(String(200), nullable=False)
    amount = Column(Numeric(10, 2), nullable=False)

    __table_args__ = (
        CheckConstraint("amount > 0", name="check_bill_item_amount_positive"),
    )

    bill = relationship("Bill", back_populates="items")