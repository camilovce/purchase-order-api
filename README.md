# 🛍️ Purchase Order API - Sistema de Gestión de Órdenes de Compra

## 📋 Descripción
API REST desarrollada en Django para gestión de órdenes de compra con integración SAP. Sistema robusto con autenticación JWT, manejo de errores con circuit breaker pattern, y documentación automática con Swagger.

## ✨ Características Principales

- **🔐 Autenticación JWT** - Sistema seguro de autenticación con tokens
- **📊 Gestión de Órdenes** - CRUD completo para órdenes de compra
- **🔄 Integración SAP** - Sincronización de proveedores con sistema SAP (mock/real)
- **📝 Documentación Automática** - Swagger/OpenAPI integrado
- **🛡️ Circuit Breaker** - Protección contra fallos de servicios externos
- **📈 Logs Detallados** - Sistema completo de auditoría y logging
- **✅ Tests Incluidos** - Cobertura de tests unitarios y de integración
- **🚀 Manejo de Errores Avanzado** - Sistema robusto de manejo de excepciones

## 🛠️ Tecnologías Utilizadas

- **Backend:** Django 4.2.7, Django REST Framework 3.14
- **Base de Datos:** SQLite (desarrollo) / PostgreSQL ready (producción)
- **Autenticación:** JWT (djangorestframework-simplejwt)
- **Documentación:** drf-yasg (Swagger/OpenAPI)
- **Testing:** Django Test Framework
- **Integración Externa:** Requests + Tenacity (retry logic)

## 📦 Instalación

### Prerrequisitos
- Python 3.10 o superior
- pip
- virtualenv (recomendado)

### Pasos de Instalación

1. **Clonar el repositorio**
```bash
git clone https://github.com/tu-usuario/purchase-order-api.git
cd purchase-order-api
```

2. **Crear entorno virtual**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**
```bash
# Crear archivo .env en la raíz del proyecto
cp .env.example .env
# Editar .env con tus configuraciones
```

5. **Ejecutar migraciones**
```bash
python manage.py migrate
```

6. **Crear superusuario**
```bash
python manage.py createsuperuser
```

7. **Ejecutar servidor de desarrollo**
```bash
python manage.py runserver
```

## 🚀 Uso Rápido

### Autenticación
```bash
POST /api/auth/login/
{
    "username": "admin",
    "password": "password"
}
```

### Obtener Proveedores desde SAP
```bash
GET /api/sap/providers/
Headers: Authorization: Bearer <token>
```

### Crear Orden de Compra
```bash
POST /api/orders/
Headers: Authorization: Bearer <token>
{
    "provider_id": "PROV001",
    "order_date": "2024-12-15",
    "items": [
        {
            "product_name": "Laptop",
            "quantity": 2,
            "unit_price": 1500.00
        }
    ]
}
```

## 📚 Documentación API

- **Swagger UI:** http://localhost:8000/swagger/
- **ReDoc:** http://localhost:8000/redoc/
- **Admin Panel:** http://localhost:8000/admin/

## 🧪 Tests

Ejecutar todos los tests:
```bash
python manage.py test
```

Ejecutar con cobertura:
```bash
coverage run --source='.' manage.py test
coverage report
```

## 📁 Estructura del Proyecto

```
purchase_order_api/
├── apps/
│   ├── authentication/     # Módulo de autenticación
│   ├── orders/            # Gestión de órdenes
│   └── sap_integration/   # Integración con SAP
├── purchase_order_api/    # Configuración principal
├── logs/                  # Archivos de log
├── tests/                 # Tests del proyecto
└── requirements.txt       # Dependencias
```

## 🔧 Configuración

### Variables de Entorno Principales

| Variable | Descripción | Valor por Defecto |
|----------|-------------|-------------------|
| `SECRET_KEY` | Clave secreta de Django | (requerido) |
| `DEBUG` | Modo debug | `False` |
| `SAP_USE_MOCK` | Usar datos mock de SAP | `True` |
| `SAP_BASE_URL` | URL base de SAP | `https://sap.example.com` |

## 🌟 Características Avanzadas

### Circuit Breaker Pattern
El sistema implementa circuit breaker para manejar fallos de SAP:
- Después de 5 fallos consecutivos, el circuito se abre
- Se usa caché local durante el tiempo de recuperación
- Auto-recuperación después de 5 minutos

### Sistema de Logs
- Logs rotativos con límite de tamaño
- Niveles: DEBUG, INFO, WARNING, ERROR, CRITICAL
- Almacenamiento en `logs/api.log`

### Validaciones de Negocio
- Validación de transiciones de estado
- Límites de montos
- Verificación de formatos de ID
- Prevención de fechas futuras en órdenes

## 📝 Pendientes / Mejoras Futuras

- [ ] Implementar WebSockets para notificaciones en tiempo real
- [ ] Agregar caché con Redis
- [ ] Implementar rate limiting
- [ ] Agregar exportación a PDF/Excel
- [ ] Integración con sistema de emails
- [ ] Dashboard de métricas

## 👥 Autor

**[Tu Nombre]**
- Email: tu.email@example.com
- LinkedIn: [tu-linkedin]
- GitHub: [tu-github]

## 📄 Licencia

Este proyecto fue desarrollado como parte de un proceso de selección técnica.

---

**Nota:** Este proyecto incluye datos mock para pruebas. Para integración real con SAP, configure `SAP_USE_MOCK=False` en el archivo `.env`.