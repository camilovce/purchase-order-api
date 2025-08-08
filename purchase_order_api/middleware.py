import logging
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)

class SAPExceptionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_exception(self, request, exception):
        if isinstance(exception, (ConnectionError, TimeoutError)):
            logger.error(f"Error de conexión con SAP: {str(exception)}", 
                        extra={'request': request})
            return Response(
                {
                    "error": "SAP_NO_DISPONIBLE",
                    "message": "El servicio SAP no está disponible temporalmente",
                    "retry_after": 60
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        return None