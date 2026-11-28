from sqlalchemy import Column, Integer, String, Boolean, DateTime , ForeignKey , BigInteger
from sqlalchemy.sql import func
from app.core.database import Base

class Role(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100) , nullable=False)
    description = Column(String(250))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
            DateTime(timezone=True),
            server_default=func.now(),
            onupdate=func.now()
        )

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    role_id = Column(BigInteger, ForeignKey("roles.id"), nullable=False, default=2)
    email = Column(String(255), unique=True, index=True, nullable=False)
    phone = Column(String(15), unique=True, nullable=True)
    password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )