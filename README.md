# CMAS Payment App

Una aplicación completa de pagos para CMAS (Comisión Municipal de Agua y Saneamiento) con integración a Openpay.

## 🚀 Tecnologías

### Backend
- **FastAPI** - Framework web moderno para Python
- **SQLAlchemy** - ORM para base de datos
- **Alembic** - Migraciones de base de datos
- **SQLite** - Base de datos (desarrollo)
- **JWT** - Autenticación con tokens
- **Openpay API** - Procesamiento de pagos

### Frontend
- **React Native** - Framework móvil multiplataforma
- **Expo** - Plataforma de desarrollo React Native
- **TypeScript** - JavaScript tipado
- **React Navigation** - Navegación
- **AsyncStorage** - Persistencia local

## 📋 Características

- ✅ Autenticación JWT segura
- ✅ Gestión de cuentas CMAS
- ✅ Procesamiento de pagos con tarjeta
- ✅ Integración real con Openpay
- ✅ Dashboard en tiempo real
- ✅ Historial de pagos
- ✅ Manejo de múltiples cuentas por usuario

---

## 🚀 Cómo ejecutar el proyecto

### 1. Backend (FastAPI)
```bash
# Ir al directorio del backend
cd cmas_backend

# Iniciar el servidor (en una terminal separada)
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

### 2. Frontend (React Native + Expo)
```bash
# Ir al directorio del frontend
cd cmas_front

# Instalar dependencias (si no lo has hecho)
npm install

# Iniciar Expo
npx expo start
```

---

## 🔧 Configuración

### Credenciales Demo
- **Email**: demo@cmas.com  
- **Contraseña**: demo123

### Openpay Sandbox
⚠️ **CONFIGURACIÓN REQUERIDA**: Para usar la integración con Openpay, necesitas configurar tus propias credenciales:
1. Regístrate en [Openpay Dashboard](https://dashboard.openpay.mx/)
2. Obtén tus credenciales de sandbox
3. Configúralas en el archivo `.env` (ver `.env.example` para referencia)

---

## 🧪 Endpoints Disponibles

### API Base URL: `http://127.0.0.1:8000/api/v1`

#### Autenticación
- `POST /auth/login` - Login de usuario

#### Dashboard 
- `GET /dashboard/balance` - Obtener balance y cuentas

#### Pagos
- `POST /payments/process` - Procesar pago
- `GET /payments/history` - Historial de pagos

### 📚 Documentación completa: http://127.0.0.1:8000/docs

---

## 💰 Datos de Demo Creados

- **👤 Usuario**: Emilio León (demo@cmas.com)
- **🏠 Cuenta**: 73810 - Casa Principal
- **📍 Dirección**: Av. Revolución 123, Col. Centro, Mazatlán, Sin.
- **💳 Tarjeta**: **** **** **** 1111 (Visa Banamex)
- **💰 Deuda actual**: Variable (usar comandos de gestión)

---

## 🛠️ Comandos de Gestión (Backend)

### Resetear deuda para nuevas pruebas
```bash
cd cmas_backend
python reset_demo_debt.py
```

### Verificar estado actual de la cuenta
```bash
python check_demo_status.py
```

### Verificar información del usuario
```bash
python verify_user.py
```

---

## 🔄 Flujo Completo Probado

1. ✅ **Login** - Autenticación JWT funcional
2. ✅ **Balance** - Mostrar cuentas y deuda actualizada
3. ✅ **Pagos** - Procesamiento con Openpay sandbox
4. ✅ **Historial** - Registro de transacciones

---

## 📱 Frontend Actualizado

### Cambios realizados:
- **LoginScreen**: Conectado a API real con validación
- **BalanceScreen**: Muestra datos reales del backend
- **API Service**: Servicio completo para comunicación HTTP
- **Auth Context**: Manejo global del estado de autenticación
- **AsyncStorage**: Persistencia local de tokens

### Próximas mejoras sugeridas:
- Actualizar SelectCardScreen y CVVScreen para usar la API
- Implementar manejo de errores más robusto  
- Agregar refresh tokens automático
- Mejorar UX con loading states

---

## 🛠️ Tecnologías Utilizadas

### Backend:
- **FastAPI** 0.104.1
- **SQLAlchemy** 2.0.23 (async)
- **Pydantic** 2.x con settings
- **httpx** para Openpay
- **bcrypt** para hashing
- **JWT** para autenticación

### Frontend:
- **React Native** con Expo
- **TypeScript** 
- **AsyncStorage** para persistencia
- **React Navigation** 6.x

---

## 🎯 Estado Actual

### ✅ Completado:
- [x] Backend API completo y funcional
- [x] Base de datos con esquema real
- [x] Integración Openpay sandbox  
- [x] Autenticación JWT
- [x] Frontend parcialmente conectado

### 🔄 En Progreso:
- [ ] Finalizar conexión completa del frontend
- [ ] Pantallas de pago (SelectCard, CVV, Success)
- [ ] Manejo de múltiples cuentas
- [ ] Validaciones adicionales

---

¡El sistema está listo para ser usado y demostrado! 🚀
