from django.urls import path
from .views import ProvidersView

urlpatterns = [
    path('providers/', ProvidersView.as_view(), name='sap-providers'),
]