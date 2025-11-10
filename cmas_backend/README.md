# CMAS Backend

Sistema de backend desarrollado con FastAPI para la aplicación CMAS de pagos y gestión de cuentas.

## 🚀 Configuración del Proyecto

### Requisitos Previos

- Python 3.9 o superior
- PostgreSQL 
- pip (gestor de paquetes de Python)

### 📦 Instalación

1. **Crear entorno virtual:**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

2. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

3. **Configurar variables de entorno:**
Crear archivo `.env` en la raíz del proyecto:
```env
# Database
DATABASE_URL=postgresql://usuario:password@localhost:5432/cmas_db

# Security
SECRET_KEY=tu_secret_key_muy_seguro_aqui
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# OAuth
GOOGLE_CLIENT_ID=tu_google_client_id
GOOGLE_CLIENT_SECRET=tu_google_client_secret
FACEBOOK_APP_ID=tu_facebook_app_id
FACEBOOK_APP_SECRET=tu_facebook_app_secret

# CORS
ALLOWED_HOSTS=["http://localhost:3000", "http://localhost:8081"]

# Environment
ENVIRONMENT=development
```

### 🗄️ Base de Datos

1. **Crear base de datos PostgreSQL:**
```sql
CREATE DATABASE cmas_db;
```

2. **Ejecutar migraciones:**
```bash
alembic upgrade head
```

### 🎯 Ejecutar el Proyecto

```bash
# Desarrollo (con auto-reload)
python main.py

# Producción
uvicorn main:app --host 0.0.0.0 --port 8000
```

### 📁 Estructura del Proyecto

```
cmas_backend/
├── app/
│   ├── auth/           # Autenticación y autorización
│   ├── users/          # Gestión de usuarios
│   ├── accounts/       # Gestión de cuentas CMAS
│   ├── cards/          # Gestión de tarjetas
│   ├── payments/       # Procesamiento de pagos
│   └── core/           # Configuración y utilidades
├── database/           # Modelos y migraciones
├── tests/              # Tests unitarios
├── main.py            # Punto de entrada de la aplicación
├── requirements.txt   # Dependencias
└── .env              # Variables de entorno
```

### 🔧 API Endpoints

#### Autenticación
- `POST /api/v1/auth/register` - Registro de usuario
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/refresh` - Renovar token
- `POST /api/v1/auth/logout` - Logout

#### Usuarios
- `GET /api/v1/users/profile` - Perfil del usuario
- `PUT /api/v1/users/profile` - Actualizar perfil

#### Cuentas
- `GET /api/v1/accounts/` - Listar cuentas del usuario
- `POST /api/v1/accounts/` - Agregar nueva cuenta
- `GET /api/v1/accounts/{account_id}/balance` - Consultar saldo

#### Tarjetas
- `GET /api/v1/cards/` - Listar tarjetas guardadas
- `POST /api/v1/cards/` - Agregar nueva tarjeta
- `DELETE /api/v1/cards/{card_id}` - Eliminar tarjeta

#### Pagos
- `POST /api/v1/payments/process` - Procesar pago
- `GET /api/v1/payments/history` - Historial de pagos

### 🛠️ Tecnologías

- **FastAPI** - Framework web moderno y rápido
- **SQLAlchemy** - ORM para base de datos
- **Alembic** - Migraciones de base de datos
- **PostgreSQL** - Base de datos principal
- **JWT** - Autenticación con tokens
- **OAuth2** - Autenticación social (Google, Facebook, Apple)
- **Pydantic** - Validación de datos
- **Pytest** - Framework de testing

### 📋 Características

- ✅ Sistema completo de autenticación
- ✅ Autenticación social (Google, Facebook, Apple)
- ✅ Gestión de múltiples cuentas CMAS
- ✅ Sistema de tarjetas seguro
- ✅ Procesamiento de pagos
- ✅ Historial de transacciones
- ✅ API RESTful completa
- ✅ Documentación automática (Swagger)
- ✅ Tests unitarios

### 🔒 Seguridad

- Autenticación JWT con refresh tokens
- Encriptación de contraseñas con bcrypt
- Validación de datos con Pydantic
- CORS configurado
- Rate limiting (próximamente)

### 🧪 Testing

```bash
# Ejecutar todos los tests
pytest

# Tests con coverage
pytest --cov=app tests/

# Tests específicos
pytest tests/auth/
```

---

**Desarrollado para CMAS** - Sistema de pagos y gestión de cuentas