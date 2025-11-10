"""
Payments router - Procesamiento de pagos con Openpay
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.core.config import settings
from app.schemas import PaymentRequest, PaymentResponse, AccountResponse, CardResponse
from app.services.openpay_service import openpay_service
from database.models import UserApp, AccountCmas, Card, Payment
import uuid
from datetime import datetime, timezone

router = APIRouter()

@router.post("/process", response_model=PaymentResponse)
async def process_payment(
    payment_request: PaymentRequest,
    db: AsyncSession = Depends(get_db)
):
    """Procesar pago con Openpay"""
    print(f"🔄 Processing payment request: {payment_request}")
    try:
        # Usar usuario demo (Emilio León con email demo)
        user_result = await db.execute(
            select(UserApp).where(UserApp.email == "demo@cmas.com")
        )
        user = user_result.scalar_one_or_none()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuario no encontrado"
            )
        
        # Obtener cuenta - convertir string a UUID
        try:
            # Asegurar que el UUID tenga el formato correcto con guiones
            if len(payment_request.account_id) == 32:
                # Si no tiene guiones, agregarlos en las posiciones correctas
                account_id_str = f"{payment_request.account_id[:8]}-{payment_request.account_id[8:12]}-{payment_request.account_id[12:16]}-{payment_request.account_id[16:20]}-{payment_request.account_id[20:]}"
            else:
                account_id_str = payment_request.account_id
                
            account_uuid = uuid.UUID(account_id_str)
        except ValueError as e:
            print(f"Error converting account_id to UUID: {payment_request.account_id} -> {e}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="ID de cuenta inválido"
            )
            
        print(f"Looking for account_id: {account_uuid}")
        account_result = await db.execute(
            select(AccountCmas).where(AccountCmas.account_id == account_uuid)
        )
        account = account_result.scalar_one_or_none()
        
        if not account:
            print(f"Account not found for UUID: {account_uuid}")
            # Debug: mostrar todas las cuentas del usuario
            all_accounts = await db.execute(
                select(AccountCmas).where(AccountCmas.user_id == user.user_id)
            )
            accounts_list = all_accounts.scalars().all()
            print(f"Available accounts for user {user.user_id}: {[str(acc.account_id) for acc in accounts_list]}")
            
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cuenta no encontrada"
            )
        
        # Obtener tarjeta
        card_result = await db.execute(
            select(Card).where(
                Card.card_id == payment_request.card_id,
                Card.user_id == user.user_id,
                Card.status == 'active'
            )
        )
        card = card_result.scalar_one_or_none()
        
        if not card:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tarjeta no encontrada o inactiva"
            )
        
        # Verificar CVV (simulado para demo)
        if len(payment_request.cvv) != 3:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="CVV inválido"
            )
        
        # Procesamiento con Openpay
        payment_data = {
            "card_token": card.token,
            "amount": payment_request.amount,
            "contract_number": account.contract_number,
            "customer_name": f"{user.first_name} {user.last_name}",
            "customer_email": user.email,
            "customer_id": settings.OPENPAY_DEFAULT_CUSTOMER_ID
        }
        
        print(f"🔄 Procesando pago REAL con Openpay: {payment_data}")
        
        # Llamar al servicio real de Openpay
        openpay_result = await openpay_service.process_payment(payment_data)
        
        print(f"📝 Respuesta de Openpay: {openpay_result}")
        
        if not openpay_result.get("success"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Error en Openpay: {openpay_result.get('error', 'Error desconocido')}"
            )
        
        # Crear registro de pago
        payment_status = "completed" if openpay_result["status"] == "completed" else openpay_result["status"]
        
        new_payment = Payment(
            payment_id=uuid.uuid4(),
            user_id=user.user_id,
            account_id=account.account_id,
            card_id=card.card_id,
            amount=payment_request.amount,
            date_time=datetime.now(timezone.utc),
            status=payment_status,
            transaction_id=openpay_result["transaction_id"],
            response_message=openpay_result["response_message"]
        )
        
        db.add(new_payment)
        
        # Actualizar deuda de la cuenta (restar el monto pagado)
        account.debt = max(0, account.debt - payment_request.amount)
        
        await db.commit()
        # No necesitamos refresh aquí, ya tenemos los datos actualizados
        
        # Respuesta
        return PaymentResponse(
            payment_id=str(new_payment.payment_id),
            amount=new_payment.amount,
            status=new_payment.status,
            transaction_id=new_payment.transaction_id,
            date_time=new_payment.date_time,
            account=AccountResponse(
                account_id=str(account.account_id),
                contract_number=account.contract_number,
                alias=account.alias,
                name=account.name,
                address=account.address,
                debt=account.debt
            ),
            card=CardResponse(
                card_id=card.card_id,
                alias=card.alias,
                brand=card.brand,
                last_digit=card.last_digit,
                exp_month=card.exp_month,
                exp_year=card.exp_year,
                status=card.status
            )
        )
        
    except HTTPException:
        raise
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error procesando pago: {str(e)}"
        )

@router.get("/history")
async def get_payment_history(
    limit: int = 10,
    db: AsyncSession = Depends(get_db)
):
    """Obtener historial de pagos"""
    try:
        # Usar usuario demo (Emilio León con email demo)
        user_result = await db.execute(
            select(UserApp).where(UserApp.email == "demo@cmas.com")
        )
        user = user_result.scalar_one_or_none()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuario no encontrado"
            )
        
        # Obtener historial de pagos
        payments_result = await db.execute(
            select(Payment)
            .where(Payment.user_id == user.user_id)
            .order_by(Payment.date_time.desc())
            .limit(limit)
        )
        payments = payments_result.scalars().all()
        
        return {
            "payments": [
                {
                    "payment_id": str(payment.payment_id),
                    "amount": payment.amount,
                    "status": payment.status,
                    "transaction_id": payment.transaction_id,
                    "date_time": payment.date_time,
                    "response_message": payment.response_message
                }
                for payment in payments
            ],
            "total": len(payments)
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error obteniendo historial: {str(e)}"
        )