from sqlalchemy import Column, Integer, String, TIMESTAMP, text
from database import Base

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    contact_number = Column(String, index=True)
    user_name = Column(String)
    product_name = Column(String)
    product_review = Column(String)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'))