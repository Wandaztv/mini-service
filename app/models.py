from sqlalchemy import Column, Integer, String, DateTime, func
from db import Base

class Submission(Base):
    __tablename__ = 'submissions'
    id = Column(Integer, primary_key=True, index=True)
    text = Column(String(1024), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
