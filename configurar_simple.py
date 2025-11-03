#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configurador Simple de Navision - Sin emojis para compatibilidad
"""

import json
import os
import sys

def crear_configuracion_navision():
    """Crea configuración de Navision paso a paso"""
    
    print("=" * 70)
    print("CONFIGURADOR DE INTEGRACION NAVISION")
    print("=" * 70)
    print()
    print("Vamos a configurar la conexion con su sistema Navision")
    print("Responda las siguientes preguntas:")
    print()
    
    config = {}
    
    # 1. Tipo de instalacion
    print("1. TIPO DE INSTALACION:")
    print("   - Si su Navision esta en la nube (Business Central Online): 1")
    print("   - Si su Navision es on-premises (servidor local): 2")
    
    while True:
        tipo = input("Seleccione tipo (1 o 2): ").strip()
        if tipo == "1":
            config["connection_type"] = "business_central_online"
            break
        elif tipo == "2":
            config["connection_type"] = "navision_on_premises"
            break
        else:
            print("   [ERROR] Opcion invalida. Intente de nuevo.")
    
    print()
    
    # 2. URL del servidor
    if config["connection_type"] == "business_central_online":
        print("2. URL DEL SERVICIO (Business Central Online):")
        print("   Ejemplo: https://api.businesscentral.dynamics.com/v2.0/tu-tenant/tu-compania")
    else:
        print("2. URL DEL SERVICIO (Navision On-Premises):")
        print("   Ejemplo: http://tu-servidor:7048/DynamicsNAV130")
    
    config["navision_url"] = input("Ingrese la URL completa: ").strip()
    
    # 3. Tenant ID (solo para Business Central Online)
    if config["connection_type"] == "business_central_online":
        print("3. TENANT ID:")
        print("   Se encuentra en Azure Portal -> App Registrations")
        config["tenant_id"] = input("Ingrese el Tenant ID: ").strip()
        
        print("4. CLIENT ID:")
        print("   Se encuentra en Azure Portal -> App Registrations")
        config["client_id"] = input("Ingrese el Client ID: ").strip()
        
        print("5. CLIENT SECRET:")
        print("   Se genera en Azure Portal -> App Registrations")
        config["client_secret"] = input("Ingrese el Client Secret: ").strip()
    
    # 6. Credenciales para on-premises
    else:
        print("3. USUARIO:")
        config["username"] = input("Ingrese el usuario: ").strip()
        
        print("4. WEB SERVICE ACCESS KEY:")
        print("   Se encuentra en Navision -> Users -> Edit User")
        config["web_service_key"] = input("Ingrese la Web Service Access Key: ").strip()
    
    # 7. Compania
    print("5. NOMBRE DE LA COMPANIA:")
    print("   Ejemplo: CRONUS ES, Mi Empresa, etc.")
    config["company_name"] = input("Ingrese el nombre de la compania: ").strip()
    
    # 8. Configuracion adicional
    print("6. INTERVALO DE SINCRONIZACION (en minutos):")
    print("   Minimo: 1, Maximo: 1440 (24 horas)")
    
    while True:
        intervalo = input("Intervalo (recomendado: 60): ").strip()
        if not intervalo:
            intervalo = "60"
        try:
            intervalo_int = int(intervalo)
            if 1 <= intervalo_int <= 1440:
                config["sync_interval_minutes"] = intervalo_int
                break
            else:
                print("   [ERROR] El intervalo debe estar entre 1 y 1440 minutos")
        except ValueError:
            print("   [ERROR] Debe ser un numero entero")
    
    # 9. Configuraciones avanzadas
    print("7. ACTIVAR SINCRONIZACION AUTOMATICA?")
    print("   Esto hara que el sistema se sincronice automaticamente")
    
    auto_sync = input("Activar sincronizacion automatica? (s/n): ").strip().lower()
    config["auto_sync"] = auto_sync in ['s', 'si', 'y', 'yes', '1']
    
    # 10. Guardar configuracion
    print()
    print("GUARDANDO CONFIGURACION...")
    
    with open('navision_config.json', 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print("[OK] Configuracion guardada en: navision_config.json")
    print()
    
    return config

def probar_conexion():
    """Prueba la configuracion actual"""
    print("=" * 50)
    print("PROBANDO CONEXION NAVISION")
    print("=" * 50)
    
    if not os.path.exists('navision_config.json'):
        print("[ERROR] No se encuentra configuracion. Ejecute primero la configuracion.")
        return False
    
    with open('navision_config.json', 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    print("[INFO] Cargando configuracion...")
    print(f"   - URL: {config.get('navision_url', 'No configurada')}")
    print(f"   - Tipo: {config.get('connection_type', 'No configurado')}")
    print(f"   - Compania: {config.get('company_name', 'No configurada')}")
    print()
    
    # Aqui se implementaria la prueba real de conexion
    print("[SIMULACION] En una implementacion real, aqui se probaria la conexion")
    print("   con el servidor Navision usando las credenciales configuradas.")
    print()
    print("[OK] Para probar la conexion real, ejecute: python demo_navision.py")
    
    return True

def mostrar_configuracion():
    """Muestra la configuracion actual"""
    print("=" * 50)
    print("CONFIGURACION ACTUAL")
    print("=" * 50)
    
    if not os.path.exists('navision_config.json'):
        print("[INFO] No se encuentra configuracion previa")
        return
    
    with open('navision_config.json', 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    print("[CONFIG] Detalles de configuracion:")
    for clave, valor in config.items():
        # Ocultar valores sensibles
        if clave in ['client_secret', 'web_service_key']:
            print(f"   - {clave}: {'*' * len(str(valor))}")
        else:
            print(f"   - {clave}: {valor}")
    
    print()

def main():
    """Funcion principal"""
    while True:
        print("=" * 70)
        print("MENU CONFIGURADOR NAVISION")
        print("=" * 70)
        print("1. Configurar nueva integracion")
        print("2. Probar conexion actual")
        print("3. Ver configuracion actual")
        print("4. Eliminar configuracion")
        print("0. Salir")
        print()
        
        opcion = input("Seleccione una opcion (0-4): ").strip()
        
        if opcion == "1":
            try:
                config = crear_configuracion_navision()
                print()
                print("[SUCCESS] Configuracion completada!")
                print()
                print("Proximos pasos:")
                print("1. Ejecute: python demo_navision.py (para probar la conexion)")
                print("2. Ejecute: python app.py (para iniciar la aplicacion)")
                print("3. Abra: http://localhost:5000/navision")
                print()
            except KeyboardInterrupt:
                print("\n[INFO] Configuracion cancelada por el usuario")
                print()
        
        elif opcion == "2":
            probar_conexion()
            input("\nPresione Enter para continuar...")
        
        elif opcion == "3":
            mostrar_configuracion()
            input("Presione Enter para continuar...")
        
        elif opcion == "4":
            if os.path.exists('navision_config.json'):
                confirmacion = input("Esta seguro de eliminar la configuracion? (s/n): ").strip().lower()
                if confirmacion in ['s', 'si', 'y', 'yes']:
                    os.remove('navision_config.json')
                    print("[OK] Configuracion eliminada")
            else:
                print("[INFO] No hay configuracion para eliminar")
            input("Presione Enter para continuar...")
        
        elif opcion == "0":
            print("Saliendo del configurador...")
            break
        
        else:
            print("[ERROR] Opcion invalida. Intente de nuevo.")
            print()

if __name__ == "__main__":
    main()