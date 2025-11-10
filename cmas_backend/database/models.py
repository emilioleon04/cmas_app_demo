"""
Base database models for CMAS system - Adaptado al esquema real
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Numeric, ForeignKey, CHAR, SmallInteger, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid


class UserApp(Base):
    """User model - Tabla user_app"""
    __tablename__ = "user_app"
    
    user_id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(100), unique=True, nullable=False)
    telephone = Column(String(15), nullable=False)
    password = Column(String(100), nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    
    # Relationships
    # Relaciones principales para la demo
    accounts = relationship("AccountCmas", back_populates="user")
    cards = relationship("Card", back_populates="user")
    payments = relationship("Payment", back_populates="user")
    # Otras relaciones comentadas para simplificar la demo
    # notifications = relationship("NotificationHistory", back_populates="user")
    # reports = relationship("ServiceReport", back_populates="user") 
    # device_tokens = relationship("DeviceToken", back_populates="user")


class AccountCmas(Base):
    """CMAS Account model - Tabla account_cmas"""
    __tablename__ = "account_cmas"
    
    account_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    contract_number = Column(String(20), nullable=False)
    alias = Column(String(50), nullable=False)
    name = Column(String(200), nullable=False)
    address = Column(String(200), nullable=False)
    debt = Column(Integer, nullable=False)
    user_id = Column(Integer, ForeignKey("user_app.user_id", ondelete="CASCADE"), nullable=False)
    
    # Relationships
    # Relaciones principales para la demo
    user = relationship("UserApp", back_populates="accounts")
    payments = relationship("Payment", back_populates="account")
    # reports = relationship("ServiceReport", back_populates="account")


class Card(Base):
    """Credit/Debit Card model - Tabla card"""
    __tablename__ = "card"
    
    card_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user_app.user_id", ondelete="CASCADE"), nullable=False)
    token = Column(String(255), unique=True, nullable=False)
    alias = Column(String(100), nullable=True)
    brand = Column(String(50), nullable=False)
    last_digit = Column(CHAR(4), nullable=False)
    exp_month = Column(SmallInteger, nullable=False)
    exp_year = Column(SmallInteger, nullable=False)
    status = Column(String(20), nullable=False, default='active')
    registered_at = Column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    
    # Check constraint for month
    __table_args__ = (
        CheckConstraint('exp_month >= 1 AND exp_month <= 12', name='chk_exp_month'),
    )
    
    # Relationships
    user = relationship("UserApp", back_populates="cards")
    payments = relationship("Payment", back_populates="card")


class Payment(Base):
    """Payment transaction - Tabla payment"""
    __tablename__ = "payment"
    
    payment_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(Integer, ForeignKey("user_app.user_id", ondelete="RESTRICT"), nullable=False)
    account_id = Column(UUID(as_uuid=True), ForeignKey("account_cmas.account_id", ondelete="RESTRICT"), nullable=False)
    card_id = Column(Integer, ForeignKey("card.card_id", ondelete="SET NULL"), nullable=True)
    amount = Column(Numeric(10, 2), nullable=False)
    date_time = Column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    status = Column(String(35), nullable=False)
    transaction_id = Column(String(255), unique=True, nullable=True)
    response_message = Column(String(255), nullable=True)
    
    # Relationships
    user = relationship("UserApp", back_populates="payments")
    account = relationship("AccountCmas", back_populates="payments")
    card = relationship("Card", back_populates="payments")