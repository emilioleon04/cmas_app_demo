"""
Dashboard/Balance router - Datos principales para la app
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload, joinedload
from app.core.database import get_db
from app.core.security import verify_token
from app.schemas import BalanceResponse, UserResponse, AccountResponse, CardResponse, PaymentResponse
from database.models import UserApp, AccountCmas, Card, Payment

router = APIRouter()

async def get_current_user(token: str, db: AsyncSession) -> UserApp:
    """Obtener usuario actual desde token JWT"""
    payload = verify_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido"
        )
    
    user_id = payload.get("user_id")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido"
        )
    
    result = await db.execute(
        select(UserApp).where(UserApp.user_id == user_id)
    )
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    return user

@router.get("/balance", response_model=BalanceResponse)
async def get_balance(
    db: AsyncSession = Depends(get_db),
    # token: str = Depends(oauth2_scheme)  # Comentado para demo
):
    """Obtener balance completo del usuario - Para demo usamos usuario fijo"""
    try:
        # Para demo, usar usuario demo directamente
        result = await db.execute(
            select(UserApp)
            .options(
                selectinload(UserApp.accounts),
                selectinload(UserApp.cards),
                selectinload(UserApp.payments)
            )
            .where(UserApp.email == "demo@cmas.com")
        )
        user = result.scalar_one_or_none()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuario demo no encontrado"
            )
        
        # Convertir accounts
        accounts = []
        for account in user.accounts:
            accounts.append(AccountResponse(
                account_id=str(account.account_id),
                contract_number=account.contract_number,
                alias=account.alias,
                name=account.name,
                address=account.address,
                debt=account.debt
            ))
        
        # Convertir cards
        cards = []
        for card in user.cards:
            if card.status == 'active':
                cards.append(CardResponse(
                    card_id=card.card_id,
                    alias=card.alias,
                    brand=card.brand,
                    last_digit=card.last_digit,
                    exp_month=card.exp_month,
                    exp_year=card.exp_year,
                    status=card.status
                ))
        
        # Obtener pagos recientes de forma más simple
        recent_payments_result = await db.execute(
            select(Payment)
            .where(Payment.user_id == user.user_id)
            .order_by(Payment.date_time.desc())
            .limit(5)
        )
        recent_payments_data = recent_payments_result.scalars().all()
        
        recent_payments = []
        for payment in recent_payments_data:
            # Obtener account por separado
            account_result = await db.execute(
                select(AccountCmas).where(AccountCmas.account_id == payment.account_id)
            )
            payment_account = account_result.scalar_one_or_none()
            
            # Obtener card por separado si existe
            card_response = None
            if payment.card_id:
                card_result = await db.execute(
                    select(Card).where(Card.card_id == payment.card_id)
                )
                payment_card = card_result.scalar_one_or_none()
                if payment_card:
                    card_response = CardResponse(
                        card_id=payment_card.card_id,
                        alias=payment_card.alias,
                        brand=payment_card.brand,
                        last_digit=payment_card.last_digit,
                        exp_month=payment_card.exp_month,
                        exp_year=payment_card.exp_year,
                        status=payment_card.status
                    )
            
            if payment_account:
                recent_payments.append(PaymentResponse(
                    payment_id=str(payment.payment_id),
                    amount=payment.amount,
                    status=payment.status,
                    transaction_id=payment.transaction_id,
                    date_time=payment.date_time,
                    account=AccountResponse(
                        account_id=str(payment_account.account_id),
                        contract_number=payment_account.contract_number,
                        alias=payment_account.alias,
                        name=payment_account.name,
                        address=payment_account.address,
                        debt=payment_account.debt
                    ),
                    card=card_response
                ))
        
        return BalanceResponse(
            user=UserResponse(
                user_id=user.user_id,
                email=user.email,
                telephone=user.telephone,
                first_name=user.first_name,
                last_name=user.last_name,
                created_at=user.created_at
            ),
            accounts=accounts,
            cards=cards,
            recent_payments=recent_payments
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error obteniendo balance: {str(e)}"
        )