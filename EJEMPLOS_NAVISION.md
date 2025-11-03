# EJEMPLOS DE CONFIGURACIÓN NAVISION

## EJEMPLO 1: Business Central Online (Nube)

```json
{
  "connection_type": "business_central_online",
  "navision_url": "https://api.businesscentral.dynamics.com/v2.0/mi-tenant/MiEmpresa",
  "tenant_id": "12345678-1234-1234-1234-123456789012",
  "client_id": "87654321-4321-4321-4321-210987654321",
  "client_secret": "tu_client_secret_aqui",
  "company_name": "Mi Empresa",
  "sync_interval_minutes": 60,
  "auto_sync": true
}
```

## EJEMPLO 2: Navision On-Premises (Servidor Local)

```json
{
  "connection_type": "navision_on_premises",
  "navision_url": "http://192.168.1.100:7048/DynamicsNAV130",
  "username": "WS_USER",
  "web_service_key": "tu_web_service_access_key_completa",
  "company_name": "CRONUS ES",
  "sync_interval_minutes": 60,
  "auto_sync": true
}
```

## CÓMO OBTENER CADA VALOR

### Para Business Central Online:

1. **navision_url**: 
   - Reemplaza `mi-tenant` con tu Tenant ID
   - Reemplaza `MiEmpresa` con el nombre exacto de tu compañía

2. **tenant_id**: 
   - Azure Portal → Azure AD → Overview → Tenant ID

3. **client_id**: 
   - Azure Portal → App Registrations → Tu app → Application (client) ID

4. **client_secret**: 
   - Azure Portal → App Registrations → Tu app → Certificates & secrets → New client secret

### Para Navision On-Premises:

1. **navision_url**: 
   - Reemplaza `192.168.1.100` con tu IP o nombre del servidor
   - Reemplaza `7048` con tu puerto NAV
   - Reemplaza `DynamicsNAV130` con tu instancia NAV

2. **username**: 
   - Usuario con permisos de Web Service en NAV

3. **web_service_key**: 
   - NAV → Users → Edit User → Web Service Access Key → Generate

## CÓMO USAR

1. Elige el ejemplo que corresponde a tu instalación
2. Reemplaza todos los valores de ejemplo con tus datos reales
3. Guarda el contenido en un archivo llamado `navision_config.json`
4. Ejecuta `python demo_navision.py` para probar la conexión