#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configurador de Integración con Microsoft Dynamics NAV/Business Central
Script para configurar fácilmente la integración desde línea de comandos
"""

import json
import os
import sys
from navision_connector import crear_configuracion_navision

def mostrar_menu_principal():
    """Mostrar menú principal del configurador"""
    print("=" * 80)
    print("🔧 CONFIGURADOR DE INTEGRACIÓN NAVISION")
    print("=" * 80)
    print()
    print("Este configurador le ayudará a conectar su sistema de inventario")
    print("con Microsoft Dynamics NAV/Business Central.")
    print()
    print("Opciones disponibles:")
    print("1. Configurar nueva integración")
    print("2. Modificar integración existente")
    print("3. Probar conexión actual")
    print("4. Ver configuración actual")
    print("5. Ejecutar sincronización de prueba")
    print("6. Eliminar configuración")
    print("0. Salir")
    print()
    return input("Seleccione una opción (0-6): ").strip()

def crear_configuracion():
    """Crear nueva configuración de integración"""
    print("\n" + "=" * 60)
    print("🆕 CREANDO NUEVA INTEGRACIÓN")
    print("=" * 60)
    
    try:
        config = crear_configuracion_navision()
        
        # Guardar configuración
        with open('navision_config.json', 'w') as f:
            json.dump(config, f, indent=2)
        
        print("\n✅ ¡Configuración creada exitosamente!")
        print(f"📁 Archivo guardado: navision_config.json")
        
        # Preguntar si desea probar la conexión
        if input("\n¿Desea probar la conexión ahora? (s/n): ").lower() == 's':
            probar_conexion()
            
    except Exception as e:
        print(f"\n❌ Error creando configuración: {e}")

def probar_conexion():
    """Probar la conexión con Navision"""
    print("\n" + "=" * 60)
    print("🔍 PROBANDO CONEXIÓN")
    print("=" * 60)
    
    if not os.path.exists('navision_config.json'):
        print("❌ No se encontró archivo de configuración.")
        return
    
    try:
        # Cargar configuración
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        # Importar y probar
        from navision_connector import NavisionConnector
        
        print("⏳ Conectando con Navision...")
        navision = NavisionConnector(config)
        
        if navision.authenticate():
            print("✅ ¡Conexión exitosa!")
            
            # Probar obtener productos
            print("⏳ Obteniendo lista de productos...")
            items = navision.get_items()
            
            print(f"📦 Productos encontrados: {len(items)}")
            
            if items:
                print("\nPrimeros productos:")
                for i, item in enumerate(items[:3]):
                    print(f"  {i+1}. {item.get('number', 'N/A')} - {item.get('displayName', 'N/A')}")
                    
            # Probar obtener ubicaciones
            print("\n⏳ Obteniendo ubicaciones...")
            locations = navision.get_locations()
            print(f"🏪 Ubicaciones encontradas: {len(locations)}")
            
        else:
            print("❌ No se pudo establecer conexión.")
            
    except Exception as e:
        print(f"❌ Error probando conexión: {e}")

def ejecutar_sincronizacion():
    """Ejecutar sincronización de prueba"""
    print("\n" + "=" * 60)
    print("🔄 SINCRONIZACIÓN DE PRUEBA")
    print("=" * 60)
    
    if not os.path.exists('navision_config.json'):
        print("❌ No se encontró archivo de configuración.")
        return
        
    if not os.path.exists('inventario.db'):
        print("❌ No se encontró base de datos local (inventario.db).")
        print("   Ejecute primero: python INSTALAR_TODO.py")
        return
    
    try:
        # Cargar configuración
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        from navision_connector import NavisionSync
        
        print("⏳ Iniciando sincronización...")
        sync = NavisionSync('inventario.db', config)
        
        result = sync.sync_inventory_from_navision()
        
        if "error" not in result:
            print("✅ ¡Sincronización completada exitosamente!")
            print(f"📊 Resumen:")
            print(f"   • Productos actualizados: {result.get('updated', 0)}")
            print(f"   • Productos creados: {result.get('created', 0)}")
            print(f"   • Errores: {result.get('errors', 0)}")
        else:
            print(f"❌ Error en sincronización: {result['error']}")
            
    except Exception as e:
        print(f"❌ Error ejecutando sincronización: {e}")

def ver_configuracion():
    """Mostrar configuración actual"""
    print("\n" + "=" * 60)
    print("📋 CONFIGURACIÓN ACTUAL")
    print("=" * 60)
    
    if not os.path.exists('navision_config.json'):
        print("❌ No se encontró archivo de configuración.")
        return
    
    try:
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        print(f"🏷️  Tipo de Integración: {config.get('type', 'N/A')}")
        print(f"🔗 URL Base: {config.get('base_url', 'N/A')}")
        print(f"🏢 Company ID: {config.get('company_id', 'N/A')}")
        print(f"⏱️  Intervalo de Sincronización: {config.get('sync_interval', 'N/A')} segundos")
        
        auth = config.get('authentication', {})
        print(f"\n🔐 Autenticación:")
        print(f"   Método: {auth.get('method', 'N/A')}")
        
        if auth.get('method') == 'oauth2':
            print(f"   Client ID: {auth.get('client_id', 'N/A')}")
            print(f"   Tenant ID: {auth.get('tenant_id', 'N/A')}")
        elif auth.get('method') == 'basic':
            print(f"   Usuario: {auth.get('username', 'N/A')}")
        elif auth.get('method') == 'token':
            print(f"   Environment ID: {auth.get('environment_id', 'N/A')}")
            token_preview = auth.get('access_token', '')[:20] + '...' if len(auth.get('access_token', '')) > 20 else auth.get('access_token', '')
            print(f"   Access Token: {token_preview}")
        
    except Exception as e:
        print(f"❌ Error leyendo configuración: {e}")

def eliminar_configuracion():
    """Eliminar configuración actual"""
    print("\n" + "=" * 60)
    print("🗑️  ELIMINAR CONFIGURACIÓN")
    print("=" * 60)
    
    if not os.path.exists('navision_config.json'):
        print("❌ No se encontró archivo de configuración.")
        return
    
    confirmacion = input("⚠️  ¿Está seguro de que desea eliminar la configuración? (escriba 'ELIMINAR'): ")
    
    if confirmacion == 'ELIMINAR':
        try:
            os.remove('navision_config.json')
            print("✅ Configuración eliminada exitosamente.")
        except Exception as e:
            print(f"❌ Error eliminando configuración: {e}")
    else:
        print("❌ Operación cancelada.")

def main():
    """Función principal del configurador"""
    while True:
        try:
            opcion = mostrar_menu_principal()
            
            if opcion == '0':
                print("\n👋 ¡Hasta luego!")
                break
            elif opcion == '1':
                crear_configuracion()
            elif opcion == '2':
                crear_configuracion()  # Mismo proceso para modificar
            elif opcion == '3':
                probar_conexion()
            elif opcion == '4':
                ver_configuracion()
            elif opcion == '5':
                ejecutar_sincronizacion()
            elif opcion == '6':
                eliminar_configuracion()
            else:
                print("\n❌ Opción inválida. Por favor seleccione una opción válida.")
            
            input("\nPresione Enter para continuar...")
            print("\n" * 2)  # Espaciado
            
        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")
            input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()