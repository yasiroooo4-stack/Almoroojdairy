from sqlalchemy import Column, Integer, String, Float, DateTime, func
from backend.database.connection import Base


class Farmer(Base):
    __tablename__ = "farmers"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)
    phone = Column(String(50), nullable=True)
    location = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Collection(Base):
    __tablename__ = "collections"

    id = Column(Integer, primary_key=True, index=True)
    farmer_code = Column(String(50), nullable=False, index=True)
    quantity = Column(Float, nullable=False)
    fat_percentage = Column(Float, nullable=True)
    quality_score = Column(Float, nullable=True)
    temperature = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
