import time
import requests
import logging
from pybreaker import CircuitBreaker
from django.conf import settings

logger = logging.getLogger(__name__)

# 1. Configuración del Circuit Breaker 
sap_breaker = CircuitBreaker(
    fail_max=5,         # 5 fallas consecutivas
    reset_timeout=60    # 60 segundos de espera
)

# 2. Función base con reintentos
def call_sap_service(endpoint, max_retries=3, backoff_factor=1):
    """
    Ejemplo de uso:
    response = call_sap_service('https://api.sap.com/providers')
    """
    retries = 0
    while retries < max_retries:
        try:
            response = requests.get(
                endpoint,
                timeout=settings.SAP_TIMEOUT  
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            retries += 1
            wait_time = backoff_factor * (2 ** retries)
            logger.warning(
                f"Intento {retries}/{max_retries} fallido para {endpoint}. Error: {str(e)}"
            )
            time.sleep(wait_time)
    
    logger.error(f"Fallo definitivo al conectar con SAP. Endpoint: {endpoint}")
    raise ConnectionError(f"SAP no disponible después de {max_retries} intentos")

# 3. Función protegida con Circuit Breaker
@sap_breaker
def get_sap_providers():
    """Ejemplo de uso con Circuit Breaker"""
    # Usa un endpoint simulado para desarrollo
    if settings.DEBUG:
        from .mocks import PROVIDERS_MOCK
        return PROVIDERS_MOCK
    
    # En producción usaría el endpoint real
    return call_sap_service('https://api.sap.com/providers')

SAP_TIMEOUT = 5  # segundos
