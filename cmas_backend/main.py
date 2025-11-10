"""
CMAS Backend API
Sistema de pagos y gestión de cuentas para CMAS
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app.core.config import settings
    from app.core.database import engine, Base
    config_loaded = True
except ImportError as e:
    print(f"Warning: Could not import config: {e}")
    config_loaded = False

# Import routers
try:
    from app.auth.router import router as auth_router
    from app.dashboard.router import router as dashboard_router
    from app.payments.router import router as payments_router
    routers_loaded = True
except ImportError as e:
    print(f"Warning: Could not import routers: {e}")
    routers_loaded = False

app = FastAPI(
    title="CMAS API",
    description="API para el sistema de pagos y gestión de cuentas CMAS",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Configuration
cors_origins = [
    "http://localhost:3000",
    "http://localhost:8081", 
    "http://localhost:19006",
    "http://127.0.0.1:8081",
    "http://127.0.0.1:19006",
    "exp://localhost:8081",
    "exp://localhost:19006"
]

if config_loaded:
    try:
        # Try to use configured hosts, fallback to default list
        cors_origins.extend(settings.ALLOWED_HOSTS)
    except:
        pass

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    """Create database tables on startup"""
    if config_loaded:
        try:
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            print("CMAS API iniciada correctamente")
        except Exception as e:
            print(f"Warning: Could not initialize database: {e}")
    else:
        print("⚠️  CMAS API iniciada sin configuración de base de datos")

@app.get("/")
async def root():
    return {
        "message": "CMAS API - Sistema de pagos y gestión de cuentas",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "cmas-api"}

# Include routers
if routers_loaded:
    app.include_router(auth_router, prefix="/api/v1/auth", tags=["Authentication"])
    app.include_router(dashboard_router, prefix="/api/v1/dashboard", tags=["Dashboard"])
    app.include_router(payments_router, prefix="/api/v1/payments", tags=["Payments"])
    print("✅ Routers incluidos correctamente")
else:
    print("⚠️  Routers no disponibles")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )