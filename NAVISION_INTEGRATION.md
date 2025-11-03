# Integración con Microsoft Dynamics NAV/Business Central

## 🎯 Descripción General

Esta integración permite la sincronización bidireccional entre el Sistema de Inventario local y Microsoft Dynamics NAV/Business Central. Los datos se mantienen sincronizados automáticamente o manualmente, dependiendo de la configuración.

## 🚀 Características Principales

- **Sincronización Bidireccional**: Desde Navision al sistema local y viceversa
- **Múltiples Tipos de Integración**: Online, On-Premises, e Inventory Visibility APIs
- **Sincronización Automática**: Configurable en intervalos personalizados
- **Sincronización Manual**: Bajo demanda desde la interfaz web
- **Monitoreo en Tiempo Real**: Estado de conexión y sincronización
- **Mapeo Automático**: Conversión automática entre formatos de datos

## 📋 Tipos de Integración Soportados

### 1. Business Central Online (Cloud)
- **URL Base**: `https://api.businesscentral.dynamics.com/v2.0/{tenant}/api/v2.0`
- **Autenticación**: OAuth 2.0
- **Requisitos**: Azure AD App Registration
- **Ideal para**: Suscripciones cloud de Business Central

### 2. Business Central On-Premises
- **URL Base**: `https://{servidor}:7048/{instancia}/api/v2.0`
- **Autenticación**: Basic Auth
- **Requisitos**: Web Services habilitados, Access Key
- **Ideal para**: Instalaciones locales de Navision/BC

### 3. Inventory Visibility APIs
- **URL Base**: URL del servicio de Inventory Visibility
- **Autenticación**: Token de acceso
- **Requisitos**: Environment ID, Access Token
- **Ideal para**: Gestión avanzada de visibilidad de inventario

## 🛠️ Configuración

### Método 1: Configurador de Línea de Comandos

```bash
# Ejecutar configurador interactivo
python configurar_navision.py

# Opciones disponibles:
# 1. Configurar nueva integración
# 2. Modificar integración existente
# 3. Probar conexión actual
# 4. Ver configuración actual
# 5. Ejecutar sincronización de prueba
# 6. Eliminar configuración
```

### Método 2: Configuración Web

1. Ejecutar la aplicación: `python app.py`
2. Abrir navegador en: http://localhost:5000
3. Ir a la sección "Microsoft Navision" en el menú lateral
4. Hacer clic en "Configurar"
5. Completar el formulario según su tipo de integración

### Método 3: Configuración Manual

Crear archivo `navision_config.json`:

```json
{
    "type": "business_central_online",
    "base_url": "https://api.businesscentral.dynamics.com/v2.0/tenant/api/v2.0",
    "authentication": {
        "method": "oauth2",
        "client_id": "your_client_id",
        "client_secret": "your_client_secret",
        "tenant_id": "your_tenant_id"
    },
    "company_id": "your_company_id",
    "sync_interval": 300
}
```

## 🔐 Configuración de Autenticación

### Business Central Online (OAuth 2.0)

1. **Registrar Aplicación en Azure AD**:
   - Ir al Azure Portal
   - Crear nueva aplicación en Azure Active Directory
   - Configurar redirect URI (si aplica)
   - Agregar permisos para Business Central APIs

2. **Obtener Credenciales**:
   - Client ID: ID de la aplicación registrada
   - Client Secret: Secreto generado en Azure AD
   - Tenant ID: ID del tenant de Azure AD

3. **Permisos Requeridos**:
   - `Dynamics 365 Business Central` - Delegated permissions
   - `API.ReadWrite.All` scope

### Business Central On-Premises (Basic Auth)

1. **Habilitar Web Services**:
   ```powershell
   Set-NAVServerConfiguration -KeyName "ODataServicesEnabled" -Value "true"
   Set-NAVServerConfiguration -KeyName "ApiServicesEnabled" -Value "true"
   ```

2. **Generar Web Service Access Key**:
   - En Business Central, ir a usuarios
   - Abrir usuario específico
   - Generar nueva Web Service Access Key

3. **Configurar URL**:
   - Puerto estándar: 7048
   - Incluir nombre de instancia si aplica

### Inventory Visibility APIs

1. **Obtener Environment ID**:
   - Del entorno de Supply Chain Management
   - Visible en la URL del entorno

2. **Obtener Access Token**:
   ```bash
   # Paso 1: Obtener Microsoft Entra Token
   curl -X POST https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token \
   -d "grant_type=client_credentials&client_id={app_id}&client_secret={secret}&scope=0cdb527f-a8d1-4bf8-9436-b352c68682b2/.default"
   
   # Paso 2: Obtener Access Token de Inventory Visibility
   curl -X POST https://securityservice.operations365.dynamics.com/token \
   -H "Api-Version: 1.0" \
   -H "Content-Type: application/json" \
   -d '{"grant_type":"client_credentials","client_assertion_type":"aad_app","client_assertion":"{entra_token}","scope":"https://inventoryservice.operations365.dynamics.com/.default","context":"{environment_id}","context_type":"finops-env"}'
   ```

## 🔄 Sincronización de Datos

### Sincronización desde Navision al Sistema Local

```python
# Automática (cada X segundos)
navision_sync.start_sync(interval=300)

# Manual
result = navision_sync.sync_inventory_from_navision()
print(f"Actualizados: {result['updated']}, Creados: {result['created']}")
```

### Sincronización desde Sistema Local a Navision

```python
# Sincronizar producto específico
success = navision_sync.sync_local_to_navision("ITEM001")

# Crear nuevo producto en Navision
navision.create_item({
    "numero": "ITEM001",
    "descripcion": "Producto de Prueba",
    "precio": 100.0,
    "inventario_actual": 50
})
```

## 📊 Entidades Sincronizadas

### Productos/Items
- **Número de producto**
- **Descripción/Nombre**
- **Unidad de medida**
- **Precio unitario**
- **Inventario actual**
- **Estado (activo/bloqueado)**
- **Categorías de producto**
- **Grupos de posting**

### Ubicaciones/Almacenes
- **Código de ubicación**
- **Nombre de ubicación**
- **Dirección**
- **Configuración de almacén**

### Movimientos de Inventario
- **Fecha del movimiento**
- **Producto**
- **Cantidad**
- **Ubicación origen/destino**
- **Tipo de movimiento**

## 🔧 API Endpoints Utilizados

### Business Central APIs
- `GET /companies/{companyId}/items` - Obtener productos
- `GET /companies/{companyId}/items?$filter=number eq '{itemNo}'` - Producto específico
- `PATCH /companies/{companyId}/items/{itemId}` - Actualizar producto
- `POST /companies/{companyId}/items` - Crear producto
- `GET /companies/{companyId}/locations` - Obtener ubicaciones

### Inventory Visibility APIs
- `POST /api/environment/{environmentId}/onhand/bulk` - Sincronización masiva
- `POST /api/environment/{environmentId}/onhand/indexquery` - Consultar inventario
- `POST /api/environment/{environmentId}/setonhand/bulk` - Establecer inventario

## 🖥️ Interfaz Web

### Dashboard de Integración

**URL**: `/navision`

**Funcionalidades**:
- Estado de la integración (configurado/conectado/sincronizando)
- Botón para probar conexión
- Botón para sincronización manual
- Control para iniciar/detener sincronización automática

### Configuración

**URL**: `/navision/configurar`

**Campos Disponibles**:
- Tipo de integración
- URL base de la API
- Credenciales de autenticación
- Company ID (opcional)
- Intervalo de sincronización

## 🐛 Solución de Problemas

### Error de Autenticación

**Síntoma**: "No se pudo autenticar con Navision"

**Posibles Causas y Soluciones**:
1. **OAuth2**:
   - Verificar Client ID, Client Secret y Tenant ID
   - Confirmar permisos de la aplicación en Azure AD
   - Validar que la aplicación esté registrada correctamente

2. **Basic Auth**:
   - Verificar usuario y Web Service Access Key
   - Confirmar que Web Services estén habilitados
   - Validar URL y puerto del servidor

3. **Token Auth**:
   - Verificar que el Access Token no haya expirado
   - Confirmar Environment ID correcto
   - Validar formato del token

### Error de Sincronización

**Síntoma**: Error durante la sincronización de datos

**Posibles Causas y Soluciones**:
1. **Conexión de red**: Verificar conectividad al servidor
2. **Permisos**: Confirmar que el usuario tiene permisos para las entidades
3. **Datos**: Verificar formato de datos y referencias válidas
4. **Conflictos**: Resolver conflictos de datos en Navision

### Error de Formato de URL

**Síntoma**: "URL base inválida" o "No se puede conectar"

**Solución**:
```
# Business Central Online
https://api.businesscentral.dynamics.com/v2.0/{tenant}/api/v2.0

# Business Central On-Premises  
https://nav.servidor.com:7048/bc/api/v2.0

# Inventory Visibility
https://inventoryservice.operations365.dynamics.com
```

## 📈 Monitoreo y Logs

### Logs de Sincronización

Los logs se escriben automáticamente con nivel INFO:
- Intentos de conexión
- Operaciones de sincronización
- Errores y excepciones
- Estado de tokens de autenticación

### Estado en Tiempo Real

Acceder a `/navision/status` para obtener estado JSON:
```json
{
    "configured": true,
    "navision_connected": true,
    "sync_running": false,
    "last_sync": "2025-10-31 20:10:00"
}
```

## 🔒 Seguridad

### Mejores Prácticas

1. **Almacenamiento de Credenciales**:
   - No commitear archivos de configuración con credenciales
   - Usar variables de entorno para producción
   - Rotar tokens de acceso regularmente

2. **Permisos**:
   - Crear usuario dedicado con permisos mínimos
   - Usar Read-Only cuando sea posible
   - Limitar acceso a solo las entidades necesarias

3. **Red**:
   - Usar HTTPS siempre que sea posible
   - Configurar firewall apropiadamente
   - Monitorear conexiones y accesos

## 🚀 Próximos Pasos

### Funcionalidades Futuras

- [ ] Sincronización de clientes y proveedores
- [ ] Integración con órdenes de compra/venta
- [ ] Reportes automáticos de discrepancias
- [ ] Sincronización de precios y descuentos
- [ ] Backup automático de configuraciones

### Soporte Adicional

Para obtener ayuda adicional:
1. Consultar la documentación oficial de Microsoft Business Central
2. Revisar los logs del sistema para errores específicos
3. Contactar al administrador de Business Central
4. Verificar permisos y configuración de la instancia

## 📚 Referencias

- [Business Central API Reference](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/api-reference/v2.0/)
- [Inventory Visibility APIs](https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-api)
- [OAuth 2.0 en Azure AD](https://learn.microsoft.com/en-us/azure/active-directory/develop/)
- [Business Central Web Services](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/webservices/web-services)