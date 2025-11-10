"""
Authentication router - Login simplificado para demo
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.core.security import verify_password, create_token_pair
from app.schemas import LoginRequest, LoginResponse, UserResponse
from database.models import UserApp

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
async def login(
    login_data: LoginRequest,
    db: AsyncSession = Depends(get_db)
):
    """Login simplificado para demo"""
    try:
        # Buscar usuario por email
        result = await db.execute(
            select(UserApp).where(UserApp.email == login_data.email)
        )
        user = result.scalar_one_or_none()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email o contraseña incorrectos"
            )
        
        # Verificar contraseña
        if not verify_password(login_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email o contraseña incorrectos"
            )
        
        # Crear tokens
        user_data = {"user_id": user.user_id, "email": user.email}
        tokens = create_token_pair(user_data)
        
        # Respuesta
        return LoginResponse(
            access_token=tokens["access_token"],
            refresh_token=tokens["refresh_token"],
            token_type=tokens["token_type"],
            user=UserResponse(
                user_id=user.user_id,
                email=user.email,
                telephone=user.telephone,
                first_name=user.first_name,
                last_name=user.last_name,
                created_at=user.created_at
            )
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error en el servidor: {str(e)}"
        )

@router.post("/demo-login", response_model=LoginResponse)
async def demo_login(db: AsyncSession = Depends(get_db)):
    """Login automático con datos de demo"""
    try:
        # Buscar usuario demo
        result = await db.execute(
            select(UserApp).where(UserApp.email == "demo@cmas.com")
        )
        user = result.scalar_one_or_none()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuario demo no encontrado. Ejecuta create_demo_data.py primero."
            )
        
        # Crear tokens
        user_data = {"user_id": user.user_id, "email": user.email}
        tokens = create_token_pair(user_data)
        
        return LoginResponse(
            access_token=tokens["access_token"],
            refresh_token=tokens["refresh_token"],
            token_type=tokens["token_type"],
            user=UserResponse(
                user_id=user.user_id,
                email=user.email,
                telephone=user.telephone,
                first_name=user.first_name,
                last_name=user.last_name,
                created_at=user.created_at
            )
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error en el servidor: {str(e)}"
        )