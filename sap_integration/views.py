from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .services import get_sap_providers  # Importar la función protegida

class ProvidersView(APIView):
    def get(self, request):
        try:
            providers = get_sap_providers()  # Usa la función con Circuit Breaker
            return Response(providers)
        except Exception as e:
            return Response(
                {"error": "SAP_UNAVAILABLE", "message": str(e)},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )