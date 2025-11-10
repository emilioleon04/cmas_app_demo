# 🚨 CHECKLIST DE SEGURIDAD PARA GIT

## ✅ ARCHIVOS SEGUROS PARA SUBIR

### Backend (`cmas_backend/`)
- ✅ `main.py`
- ✅ `requirements.txt`
- ✅ `.gitignore`
- ✅ `.env.example`
- ✅ `alembic.ini`
- ✅ `app/` (toda la carpeta)
- ✅ `database/models.py`
- ✅ `alembic/` (carpeta de migraciones)
- ✅ `tests/` (si existe)

### Frontend (`cmas_front/`)
- ✅ Todo el contenido (ya está limpio)

### Root
- ✅ `README.md`

## ❌ ARCHIVOS QUE NO DEBES SUBIR

### Backend - Archivos con credenciales
- ❌ `.env` (contiene credenciales reales)
- ❌ `*.db` (bases de datos)
- ❌ `cmas_test.db`
- ❌ `__pycache__/`
- ❌ `venv/`

### Backend - Scripts de configuración con datos sensibles
- ❌ `setup_emilio_data.py` (IDs hardcodeados)
- ❌ `setup_real_openpay_card.py` (tokens reales)
- ❌ `test_openpay_direct.py` (credenciales hardcodeadas)
- ❌ `fix_login.py` (datos de prueba)
- ❌ `create_demo_data.py`
- ❌ `check_demo_status.py`
- ❌ `reset_demo_debt.py`
- ❌ `test_login.py`
- ❌ `verify_user.py`

## 🔒 CREDENCIALES YA LIMPIADAS EN CÓDIGO

### ✅ Archivos ya seguros:
- `app/services/openpay_service.py` - Usa variables de entorno
- `app/payments/router.py` - Limpiado de IDs hardcodeados
- `app/core/config.py` - Solo configuración de variables

## 📋 COMANDOS GIT SEGUROS

### 1. Verificar estado
```bash
git status
```

### 2. Agregar solo archivos seguros
```bash
# Backend
git add cmas_backend/main.py
git add cmas_backend/requirements.txt
git add cmas_backend/.gitignore
git add cmas_backend/.env.example
git add cmas_backend/app/
git add cmas_backend/database/models.py
git add cmas_backend/alembic/

# Frontend (todo está limpio)
git add cmas_front/

# Root
git add README.md
```

### 3. Verificar que NO se agreguen archivos peligrosos
```bash
git status
# Verificar que NO aparezcan:
# - .env
# - *.db
# - setup_*.py
# - test_*.py
# - fix_*.py
```

### 4. Commit seguro
```bash
git commit -m "feat: CMAS Payment App - Backend FastAPI + Frontend React Native

- ✅ Backend FastAPI con autenticación JWT
- ✅ Integración Openpay (configuración por variables de entorno)  
- ✅ Base de datos SQLAlchemy + Alembic
- ✅ Frontend React Native + Expo + TypeScript
- ✅ Navegación y contexto de autenticación
- ✅ Dashboard en tiempo real
- ✅ Procesamiento de pagos end-to-end

🔒 Sin credenciales hardcodeadas - Todo configurado por .env"
```

## ⚠️ ANTES DE PUSH - VERIFICACIÓN FINAL

### Ejecutar estos comandos para asegurar limpieza:
```bash
# Verificar que no hay credenciales en el staging
git diff --cached | grep -i "sk_\|pk_\|md8\|arogensyk"

# Si encuentra algo, NO hagas push y limpia primero
```

## 🎯 RESULTADO FINAL

### ✅ Lo que subirás:
- Aplicación completa funcional
- Código limpio sin credenciales
- Configuración por variables de entorno
- Documentación completa
- Estructura profesional

### ❌ Lo que NO subirás:
- Credenciales de Openpay
- Base de datos con datos reales
- Scripts de configuración específicos
- Archivos temporales o de prueba

¡El repositorio estará listo para ser público o compartido con el equipo! 🚀