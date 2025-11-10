"""
Esquemas Pydantic para validación de datos
"""
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, EmailStr
from decimal import Decimal


# Auth schemas
class LoginRequest(BaseModel):
    email: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: 'UserResponse'

# User schemas
class UserBase(BaseModel):
    email: str
    telephone: str
    first_name: str
    last_name: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Account schemas
class AccountResponse(BaseModel):
    account_id: str
    contract_number: str
    alias: str
    name: str
    address: str
    debt: int  # En centavos
    
    class Config:
        from_attributes = True

# Card schemas
class CardResponse(BaseModel):
    card_id: int
    alias: Optional[str]
    brand: str
    last_digit: str
    exp_month: int
    exp_year: int
    status: str

    class Config:
        from_attributes = True

# Payment schemas
class PaymentRequest(BaseModel):
    account_id: str
    card_id: int
    amount: int  # En centavos
    cvv: str  # Para validación CVV

class CardTokenizeRequest(BaseModel):
    card_number: str
    holder_name: str
    exp_month: int
    exp_year: int
    cvv: str
    alias: Optional[str] = None

class PaymentResponse(BaseModel):
    payment_id: str
    amount: int
    status: str
    transaction_id: Optional[str]
    date_time: datetime
    account: AccountResponse
    card: Optional[CardResponse] = None  # Permitir None para pagos sin tarjeta asociada

    class Config:
        from_attributes = True

# Balance/Dashboard schemas
class BalanceResponse(BaseModel):
    user: UserResponse
    accounts: List[AccountResponse]
    cards: List[CardResponse]
    recent_payments: List[PaymentResponse]