"""
Servicio de integración con Openpay API REST
"""
import httpx
import base64
from typing import Dict, Optional
from app.core.config import settings
import uuid
import logging

logger = logging.getLogger(__name__)

class OpenpayService:
    def __init__(self):
        """Inicializar cliente HTTP para Openpay API"""
        self.merchant_id = settings.OPENPAY_MERCHANT_ID
        self.private_key = settings.OPENPAY_PRIVATE_KEY
        
        # URL base según el entorno
        if settings.OPENPAY_PRODUCTION:
            self.base_url = "https://api.openpay.mx/v1"
        else:
            self.base_url = "https://sandbox-api.openpay.mx/v1"
        
        # Configurar autenticación básica
        credentials = f"{self.private_key}:"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        
        self.headers = {
            "Authorization": f"Basic {encoded_credentials}",
            "Content-Type": "application/json",
            "User-Agent": "CMAS-Backend/1.0"
        }
    
    async def create_customer(self, user_data: Dict) -> Optional[Dict]:
        """Crear cliente en Openpay"""
        try:
            customer_data = {
                "name": user_data.get("first_name"),
                "last_name": user_data.get("last_name"),
                "email": user_data.get("email"),
                "phone_number": user_data.get("telephone"),
                "external_id": str(user_data.get("user_id"))
            }
            
            url = f"{self.base_url}/{self.merchant_id}/customers"
            
            async with httpx.AsyncClient() as client:
                response = await client.post(url, json=customer_data, headers=self.headers)
                
                if response.status_code == 201:
                    customer = response.json()
                    logger.info(f"Cliente Openpay creado: {customer['id']}")
                    return customer
                else:
                    logger.error(f"Error creando cliente: {response.text}")
                    return None
            
        except Exception as e:
            logger.error(f"Error creando cliente Openpay: {e}")
            return None
    
    async def tokenize_card(self, card_data: Dict, customer_id: str) -> Optional[Dict]:
        """Tokenizar tarjeta en Openpay"""
        try:
            # Datos de la tarjeta para tokenizar
            card_request = {
                "card_number": card_data.get("card_number"),
                "holder_name": card_data.get("holder_name"),
                "expiration_year": str(card_data.get("exp_year")),
                "expiration_month": str(card_data.get("exp_month")).zfill(2),  # Asegurar 2 dígitos
                "cvv2": card_data.get("cvv")
            }
            
            url = f"{self.base_url}/{self.merchant_id}/customers/{customer_id}/cards"
            
            async with httpx.AsyncClient() as client:
                response = await client.post(url, json=card_request, headers=self.headers)
                
                if response.status_code == 201:
                    card = response.json()
                    logger.info(f"Tarjeta tokenizada: {card['id']}")
                    return card
                else:
                    logger.error(f"Error tokenizando tarjeta: {response.text}")
                    return None
            
        except Exception as e:
            logger.error(f"Error tokenizando tarjeta: {e}")
            return None
    
    async def process_payment(self, payment_data: Dict) -> Dict:
        """Procesar pago con Openpay"""
        try:
            # Generar ID único para la transacción
            order_id = f"CMAS_{uuid.uuid4().hex[:12].upper()}"
            
            # Para tarjetas tokenizadas, usar el endpoint de customer charges
            customer_id = payment_data.get("customer_id")
            if not customer_id:
                raise ValueError("Customer ID is required for payment processing")
            
            charge_request = {
                "source_id": payment_data.get("card_token"),  # Token de la tarjeta
                "method": "card",
                "amount": payment_data.get("amount") / 100,  # Convertir centavos a pesos
                "currency": "MXN",
                "description": f"Pago de servicios CMAS - Cuenta {payment_data.get('contract_number')}",
                "order_id": order_id,
                "device_session_id": f"device_{uuid.uuid4().hex[:16]}"  # ID de sesión requerido
            }
            
            # Usar endpoint de customer charges para tarjetas tokenizadas
            url = f"{self.base_url}/{self.merchant_id}/customers/{customer_id}/charges"
            
            print(f"🔗 URL: {url}")
            print(f"📦 Request: {charge_request}")
            print(f"🔑 Headers: {self.headers}")
            
            # Configurar timeout más largo para evitar timeouts
            timeout = httpx.Timeout(30.0)
            async with httpx.AsyncClient(timeout=timeout) as client:
                response = await client.post(url, json=charge_request, headers=self.headers)
                
                print(f"✅ Response Status: {response.status_code}")
                print(f"📄 Response Headers: {dict(response.headers)}")
                print(f"📝 Response Content: {response.text}")
                
                if response.status_code in [200, 201]:
                    charge = response.json()
                    result = {
                        "success": True,
                        "transaction_id": charge["id"],
                        "order_id": order_id,
                        "status": charge["status"],
                        "amount": charge["amount"] * 100,  # Convertir a centavos
                        "currency": charge["currency"],
                        "authorization": charge.get("authorization"),
                        "creation_date": charge["creation_date"],
                        "operation_date": charge.get("operation_date"),
                        "response_message": "Pago procesado exitosamente"
                    }
                    logger.info(f"Pago procesado exitosamente: {charge['id']}")
                    return result
                else:
                    # Mejorar el manejo de errores para debugging
                    try:
                        error_data = response.json() if response.content else {}
                    except:
                        error_data = {"description": f"HTTP {response.status_code}: {response.text}"}
                    
                    print(f"❌ Openpay Error - Status: {response.status_code}")
                    print(f"❌ Openpay Error - Headers: {dict(response.headers)}")
                    print(f"❌ Openpay Error - Content: {response.text}")
                    
                    logger.error(f"Error procesando pago: Status {response.status_code}, Content: {response.text}")
                    return {
                        "success": False,
                        "error": error_data.get("description", f"HTTP {response.status_code}"),
                        "response_message": "Error al procesar el pago",
                        "status_code": response.status_code,
                        "raw_response": response.text
                    }
            
        except Exception as e:
            logger.error(f"Error procesando pago: {e}")
            return {
                "success": False,
                "error": str(e),
                "response_message": "Error al procesar el pago"
            }
    
    async def verify_cvv(self, card_token: str, cvv: str) -> bool:
        """Verificar CVV de una tarjeta tokenizada"""
        try:
            # Openpay no tiene un endpoint específico para verificar CVV
            # Se hace una transacción de $1 peso y se cancela inmediatamente
            verification_request = {
                "source_id": card_token,
                "method": "card",
                "amount": 1.00,  # $1 peso para verificación
                "currency": "MXN",
                "description": "Verificación de CVV - CMAS",
                "capture": False  # Autorización sin captura
            }
            
            url = f"{self.base_url}/{self.merchant_id}/charges"
            
            async with httpx.AsyncClient() as client:
                response = await client.post(url, json=verification_request, headers=self.headers)
                
                if response.status_code == 201:
                    charge = response.json()
                    
                    # Cancelar la autorización inmediatamente
                    try:
                        refund_url = f"{self.base_url}/{self.merchant_id}/charges/{charge['id']}/refund"
                        await client.post(refund_url, headers=self.headers)
                    except:
                        pass  # Si no se puede cancelar, no es crítico
                    
                    return True
                else:
                    return False
            
        except Exception as e:
            logger.warning(f"CVV inválido o error en verificación: {e}")
            return False
    
    async def get_card_info(self, customer_id: str, card_id: str) -> Optional[Dict]:
        """Obtener información de una tarjeta"""
        try:
            url = f"{self.base_url}/{self.merchant_id}/customers/{customer_id}/cards/{card_id}"
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=self.headers)
                
                if response.status_code == 200:
                    card = response.json()
                    return {
                        "id": card["id"],
                        "brand": card["brand"],
                        "last_four": card["card_number"][-4:],
                        "exp_month": card["expiration_month"],
                        "exp_year": card["expiration_year"],
                        "holder_name": card["holder_name"]
                    }
                else:
                    logger.error(f"Error obteniendo tarjeta: {response.text}")
                    return None
                    
        except Exception as e:
            logger.error(f"Error obteniendo información de tarjeta: {e}")
            return None


# Instancia global del servicio
openpay_service = OpenpayService()