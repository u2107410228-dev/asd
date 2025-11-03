#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuracion de Navision - Paso a Paso
Guia para configurar la integracion con Navision
"""

import json

# Template de configuracion que necesitaremos completar
config_template = {
    "connection_type": "",  # "business_central_online" o "navision_on_premises"
    "navision_url": "",     # URL completa del servicio
    "company_name": "",     # Nombre de la compania en Navision
    "sync_interval_minutes": 60,  # Intervalo de sincronizacion en minutos
    "auto_sync": True,      # Sincronizacion automatica activada
}

print("=" * 70)
print("GUIA DE CONFIGURACION NAVISION - PASO A PASO")
print("=" * 70)
print()
print("A continuacion le mostraremos los datos que necesita para cada tipo de instalacion:")
print()

# Tipo 1: Business Central Online (en la nube)
print("=" * 50)
print("TIPO 1: BUSINESS CENTRAL ONLINE (NUBE)")
print("=" * 50)
print()
print("Para configurar Business Central Online necesitará:")
print()
print("1. URL DEL SERVICIO:")
print("   Formato: https://api.businesscentral.dynamics.com/v2.0/{tenant-id}/{company-name}")
print("   Ejemplo: https://api.businesscentral.dynamics.com/v2.0/contoso/Cronus")
print()
print("2. TENANT ID:")
print("   - Vaya a Azure Portal (portal.azure.com)")
print("   - Busque 'Azure Active Directory'")
print("   - En 'Overview' verá el 'Tenant ID'")
print()
print("3. CLIENT ID:")
print("   - En Azure Portal, vaya a 'Azure Active Directory'")
print("   - Vaya a 'App registrations'")
print("   - Cree una nueva aplicacion o use una existente")
print("   - Copie el 'Application (client) ID'")
print()
print("4. CLIENT SECRET:")
print("   - En la aplicacion de Azure, vaya a 'Certificates & secrets'")
print("   - Cree un nuevo 'Client secret'")
print("   - Copie el valor (guárdelo, no se volverá a mostrar)")
print()

# Tipo 2: Navision On-Premises
print("=" * 50)
print("TIPO 2: NAVISION ON-PREMISES (SERVIDOR LOCAL)")
print("=" * 50)
print()
print("Para configurar Navision On-Premises necesitará:")
print()
print("1. URL DEL SERVICIO:")
print("   Formato: http://{servidor}:{puerto}/{instancia}")
print("   Ejemplo: http://mi-servidor:7048/DynamicsNAV130")
print()
print("2. USUARIO:")
print("   - Usuario con permisos de Web Service")
print("   - Ejemplo: WS_USER, admin, etc.")
print()
print("3. WEB SERVICE ACCESS KEY:")
print("   - En Navision, vaya a: Administration -> IT Administration -> General")
print("   - Vaya a: 'Users' -> 'Edit User'")
print("   - En el campo 'Web Service Access Key' genere una nueva clave")
print("   - Copie la clave completa")
print()

# Informacion comun
print("=" * 50)
print("INFORMACION COMUN PARA AMBOS TIPOS")
print("=" * 50)
print()
print("NOMBRE DE LA COMPANIA:")
print("   - Nombre exacto de su compania en Navision")
print("   - Ejemplo: 'CRONUS ES', 'Mi Empresa SA', 'Company Name'")
print("   - IMPORTANTE: Use el nombre EXACTO que aparece en Navision")
print()

print("INTERVALO DE SINCRONIZACION:")
print("   - Cada cuanto tiempo se sincronizará automáticamente")
print("   - Recomendado: 60 minutos (1 hora)")
print("   - Minimo: 1 minuto")
print("   - Maximo: 1440 minutos (24 horas)")
print()

# Ejemplo de configuracion completa
print("=" * 70)
print("EJEMPLO DE CONFIGURACION COMPLETA")
print("=" * 70)
print()
print("EJEMPLO 1 - Business Central Online:")
print("""
{
  "connection_type": "business_central_online",
  "navision_url": "https://api.businesscentral.dynamics.com/v2.0/contoso/Cronus",
  "tenant_id": "12345678-1234-1234-1234-123456789012",
  "client_id": "87654321-4321-4321-4321-210987654321",
  "client_secret": "tu_client_secret_aqui",
  "company_name": "Cronus",
  "sync_interval_minutes": 60,
  "auto_sync": true
}
""")

print("EJEMPLO 2 - Navision On-Premises:")
print("""
{
  "connection_type": "navision_on_premises",
  "navision_url": "http://mi-servidor:7048/DynamicsNAV130",
  "username": "WS_USER",
  "web_service_key": "tu_web_service_access_key_aqui",
  "company_name": "CRONUS ES",
  "sync_interval_minutes": 60,
  "auto_sync": true
}
""")

print()
print("PROXIMOS PASOS:")
print("1. Complete los datos según su tipo de instalacion")
print("2. Guarde la configuracion en el archivo 'navision_config.json'")
print("3. Pruebe la conexion con: python demo_navision.py")
print("4. Inicie la aplicacion con: python app.py")
print("5. Acceda a la interfaz web en: http://localhost:5000/navision")
print()

print("¿Necesita ayuda con algún paso específico?")
print("Consultar la documentacion en: NAVISION_INTEGRATION.md")