#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para crear la configuracion de Navision con los datos del usuario
"""

import json
import os

def crear_configuracion_navision():
    """Crea la configuracion de Navision con los datos del usuario"""
    
    print("=" * 70)
    print("CREANDO CONFIGURACION NAVISION")
    print("=" * 70)
    print()
    
    # Preguntar tipo de instalacion
    print("1. TIPO DE INSTALACION:")
    print("   1 = Business Central Online (nube)")
    print("   2 = Navision On-Premises (servidor local)")
    
    while True:
        tipo = input("Seleccione tipo (1 o 2): ").strip()
        if tipo == "1":
            connection_type = "business_central_online"
            break
        elif tipo == "2":
            connection_type = "navision_on_premises"
            break
        else:
            print("   [ERROR] Opción inválida. Intente de nuevo.")
    
    # Crear configuracion base
    config = {
        "connection_type": connection_type,
        "navision_url": "",
        "company_name": "",
        "sync_interval_minutes": 60,
        "auto_sync": True
    }
    
    print()
    
    # URL del servicio
    print("2. URL DEL SERVICIO NAVISION:")
    if connection_type == "business_central_online":
        print("   Formato: https://api.businesscentral.dynamics.com/v2.0/{tenant}/{company}")
        print("   Ejemplo: https://api.businesscentral.dynamics.com/v2.0/contoso/Cronus")
    else:
        print("   Formato: http://servidor:puerto/DynamicsNAVXXX")
        print("   Ejemplo: http://mi-servidor:7048/DynamicsNAV130")
    
    config["navision_url"] = input("URL completa: ").strip()
    
    print()
    
    # Credenciales específicas
    if connection_type == "business_central_online":
        print("3. TENANT ID:")
        print("   Se encuentra en Azure Portal -> Azure AD -> Overview")
        config["tenant_id"] = input("Tenant ID: ").strip()
        
        print("4. CLIENT ID:")
        print("   Se encuentra en Azure Portal -> App Registrations -> (tu app)")
        config["client_id"] = input("Client ID: ").strip()
        
        print("5. CLIENT SECRET:")
        print("   Se encuentra en Azure Portal -> App Registrations -> (tu app) -> Certificates & secrets")
        config["client_secret"] = input("Client Secret: ").strip()
    
    else:
        print("3. USUARIO:")
        print("   Usuario con permisos de Web Service")
        config["username"] = input("Usuario: ").strip()
        
        print("4. WEB SERVICE ACCESS KEY:")
        print("   Se genera en Navision -> Users -> Edit User -> Web Service Access Key")
        config["web_service_key"] = input("Web Service Access Key: ").strip()
    
    print()
    
    # Nombre de la compania
    print("6. NOMBRE DE LA COMPANIA:")
    print("   Nombre exacto de la compania en Navision")
    print("   Ejemplo: 'CRONUS ES', 'Mi Empresa SA'")
    config["company_name"] = input("Nombre de la compania: ").strip()
    
    print()
    
    # Intervalo de sincronizacion
    print("7. INTERVALO DE SINCRONIZACIÓN (en minutos):")
    print("   Recomendado: 60 (1 hora)")
    intervalo = input("Intervalo (60): ").strip()
    if not intervalo:
        intervalo = "60"
    
    try:
        config["sync_interval_minutes"] = int(intervalo)
    except ValueError:
        config["sync_interval_minutes"] = 60
    
    # Sincronizacion automatica
    print()
    print("8. ACTIVAR SINCRONIZACIÓN AUTOMÁTICA?")
    auto = input("Activar sincronización automática? (s/n): ").strip().lower()
    config["auto_sync"] = auto in ['s', 'si', 'y', 'yes', '1']
    
    print()
    print("=" * 70)
    print("RESUMEN DE LA CONFIGURACIÓN")
    print("=" * 70)
    
    for key, value in config.items():
        if key in ['client_secret', 'web_service_key']:
            print(f"{key}: {'*' * len(str(value))}")
        else:
            print(f"{key}: {value}")
    
    print()
    
    # Confirmar
    confirm = input("¿Confirmar y guardar esta configuración? (s/n): ").strip().lower()
    if confirm not in ['s', 'si', 'y', 'yes']:
        print("Configuración cancelada.")
        return None
    
    # Guardar
    with open('navision_config.json', 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print()
    print("[OK] Configuración guardada en: navision_config.json")
    print()
    print("PRÓXIMOS PASOS:")
    print("1. Pruebe la conexión: python demo_navision.py")
    print("2. Inicie la aplicación: python app.py")
    print("3. Abra navegador: http://localhost:5000/navision")
    print()
    
    return config

if __name__ == "__main__":
    crear_configuracion_navision()