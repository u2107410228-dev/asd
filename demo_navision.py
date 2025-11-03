#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ejemplo de Uso de la Integración con Microsoft Dynamics NAV/Business Central
Demostración completa de las funcionalidades de sincronización
"""

import sys
import os
import json
import time
from datetime import datetime

# Agregar el directorio actual al path para importar módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from navision_connector import NavisionConnector, NavisionSync, crear_configuracion_navision

def mostrar_banner():
    """Mostrar banner de la demostración"""
    print("=" * 80)
    print("🚀 DEMOSTRACIÓN - INTEGRACIÓN CON MICROSOFT DYNAMICS NAV")
    print("=" * 80)
    print("Esta demostración muestra todas las funcionalidades de integración")
    print("entre el Sistema de Inventario y Microsoft Business Central/Navision")
    print("=" * 80)
    print()

def verificar_archivos():
    """Verificar que los archivos necesarios existan"""
    print("🔍 Verificando archivos necesarios...")
    
    archivos_necesarios = [
        'navision_connector.py',
        'inventario.db',
        'navision_config.json'
    ]
    
    archivos_faltantes = []
    for archivo in archivos_necesarios:
        if os.path.exists(archivo):
            print(f"   ✅ {archivo}")
        else:
            print(f"   ❌ {archivo}")
            archivos_faltantes.append(archivo)
    
    if archivos_faltantes:
        print(f"\n⚠️ Archivos faltantes: {len(archivos_faltantes)}")
        print("   Para configurar la integración:")
        print("   1. python configurar_navision.py")
        print("   2. python app.py")
        return False
    
    print("✅ Todos los archivos están presentes")
    return True

def demostrar_conexion_navision():
    """Demostrar funcionalidades básicas de conexión"""
    print("\n" + "=" * 60)
    print("🔗 DEMOSTRACIÓN DE CONEXIÓN")
    print("=" * 60)
    
    try:
        # Cargar configuración
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        print(f"📋 Configuración cargada:")
        print(f"   Tipo: {config.get('type')}")
        print(f"   URL: {config.get('base_url')}")
        print(f"   Método Auth: {config.get('authentication', {}).get('method')}")
        
        # Crear conector
        navision = NavisionConnector(config)
        
        # Probar autenticación
        print("\n🔐 Probando autenticación...")
        if navision.authenticate():
            print("✅ Autenticación exitosa")
            
            # Obtener información del sistema
            print("\n📊 Obteniendo información del sistema...")
            items = navision.get_items()
            locations = navision.get_locations()
            
            print(f"   📦 Productos encontrados: {len(items)}")
            print(f"   🏪 Ubicaciones encontradas: {len(locations)}")
            
            # Mostrar algunos ejemplos
            if items:
                print("\n📋 Ejemplos de productos:")
                for i, item in enumerate(items[:3]):
                    print(f"   {i+1}. {item.get('number', 'N/A')} - {item.get('displayName', 'N/A')}")
                    print(f"      Precio: {item.get('unitPrice', 'N/A')}")
                    print(f"      Inventario: {item.get('inventory', 'N/A')}")
            
            if locations:
                print("\n📍 Ejemplos de ubicaciones:")
                for i, location in enumerate(locations[:3]):
                    print(f"   {i+1}. {location.get('code', 'N/A')} - {location.get('name', 'N/A')}")
            
            return True
        else:
            print("❌ Error de autenticación")
            return False
            
    except Exception as e:
        print(f"❌ Error en demostración de conexión: {e}")
        return False

def demostrar_sincronizacion_manual():
    """Demostrar sincronización manual"""
    print("\n" + "=" * 60)
    print("🔄 DEMOSTRACIÓN DE SINCRONIZACIÓN MANUAL")
    print("=" * 60)
    
    try:
        # Cargar configuración
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        # Verificar que existe base de datos local
        if not os.path.exists('inventario.db'):
            print("❌ Base de datos local no encontrada")
            return False
        
        # Crear instancia de sincronización
        print("⏳ Creando instancia de sincronización...")
        sync = NavisionSync('inventario.db', config)
        
        # Ejecutar sincronización
        print("⏳ Ejecutando sincronización desde Navision al sistema local...")
        result = sync.sync_inventory_from_navision()
        
        if "error" in result:
            print(f"❌ Error en sincronización: {result['error']}")
            return False
        else:
            print("✅ ¡Sincronización completada!")
            print(f"📊 Resumen:")
            print(f"   • Productos actualizados: {result.get('updated', 0)}")
            print(f"   • Productos creados: {result.get('created', 0)}")
            print(f"   • Errores: {result.get('errors', 0)}")
            return True
            
    except Exception as e:
        print(f"❌ Error en sincronización: {e}")
        return False

def demostrar_sincronizacion_especifica():
    """Demostrar sincronización de producto específico"""
    print("\n" + "=" * 60)
    print("🎯 DEMOSTRACIÓN DE SINCRONIZACIÓN ESPECÍFICA")
    print("=" * 60)
    
    try:
        # Cargar configuración
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        # Crear conector y sincronización
        navision = NavisionConnector(config)
        sync = NavisionSync('inventario.db', config)
        
        if not navision.authenticate():
            print("❌ No se pudo autenticar con Navision")
            return False
        
        # Obtener algunos productos desde Navision para demostrar
        print("⏳ Obteniendo productos desde Navision...")
        items = navision.get_items()
        
        if not items:
            print("❌ No se encontraron productos en Navision")
            return False
        
        # Seleccionar primer producto para demostración
        primer_producto = items[0]
        numero_producto = primer_producto.get('number')
        
        print(f"\n📦 Producto seleccionado para demostración:")
        print(f"   Número: {numero_producto}")
        print(f"   Descripción: {primer_producto.get('displayName', 'N/A')}")
        print(f"   Inventario Navision: {primer_producto.get('inventory', 'N/A')}")
        
        # Sincronizar desde local a Navision
        print(f"\n⬆️ Sincronizando {numero_producto} desde sistema local a Navision...")
        success = sync.sync_local_to_navision(numero_producto)
        
        if success:
            print(f"✅ Producto {numero_producto} sincronizado exitosamente")
        else:
            print(f"❌ No se pudo sincronizar producto {numero_producto}")
        
        return success
        
    except Exception as e:
        print(f"❌ Error en sincronización específica: {e}")
        return False

def demostrar_automatizacion():
    """Demostrar sincronización automática"""
    print("\n" + "=" * 60)
    print("🤖 DEMOSTRACIÓN DE SINCRONIZACIÓN AUTOMÁTICA")
    print("=" * 60)
    
    try:
        # Cargar configuración
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        # Crear instancia de sincronización
        sync = NavisionSync('inventario.db', config)
        
        print("⏳ Iniciando sincronización automática (5 segundos)...")
        print("   (En producción, esto continuaría indefinidamente)")
        
        # Iniciar sincronización automática por 5 segundos
        sync.start_sync(5)  # Cada 5 segundos
        
        # Simular tiempo de espera
        time.sleep(6)
        
        # Obtener estado
        status = sync.get_sync_status()
        print(f"\n📊 Estado de la sincronización:")
        print(f"   Ejecutándose: {status['is_running']}")
        print(f"   Conectado a Navision: {status['navision_connected']}")
        
        # Detener sincronización
        sync.stop_sync()
        print("⏹️ Sincronización automática detenida")
        
        return True
        
    except Exception as e:
        print(f"❌ Error en automatización: {e}")
        return False

def demostrar_mapping_datos():
    """Demostrar mapeo de datos entre sistemas"""
    print("\n" + "=" * 60)
    print("🔄 DEMOSTRACIÓN DE MAPEO DE DATOS")
    print("=" * 60)
    
    try:
        # Cargar configuración
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        # Crear conector
        navision = NavisionConnector(config)
        
        if not navision.authenticate():
            print("❌ No se pudo autenticar con Navision")
            return False
        
        # Obtener un producto para demostrar mapeo
        items = navision.get_items()
        if not items:
            print("❌ No se encontraron productos")
            return False
        
        navision_item = items[0]
        
        print("📋 Mapeo de datos Navision → Sistema Local:")
        print(f"\n🔵 Datos originales en Navision:")
        for key, value in navision_item.items():
            print(f"   {key}: {value}")
        
        print(f"\n🟢 Datos mapeados al sistema local:")
        local_data = navision._map_navision_to_local(navision_item)
        for key, value in local_data.items():
            print(f"   {key}: {value}")
        
        print(f"\n🟡 Demostración inversa (Sistema Local → Navision):")
        local_data_example = {
            "numero": "DEMO001",
            "descripcion": "Producto de Demostración",
            "precio": 99.99,
            "unidad_medida": "UNIDAD",
            "inventario_actual": 100
        }
        
        navision_mapped = navision._map_local_to_navision(local_data_example)
        print(f"   Datos originales: {local_data_example}")
        print(f"   Mapeados a Navision: {navision_mapped}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error en mapeo de datos: {e}")
        return False

def mostrar_resumen_final():
    """Mostrar resumen final de la demostración"""
    print("\n" + "=" * 80)
    print("📋 RESUMEN DE LA DEMOSTRACIÓN")
    print("=" * 80)
    
    print("✅ Funcionalidades demostradas:")
    print("   1. 🔗 Conexión y autenticación con Navision")
    print("   2. 🔄 Sincronización manual de inventario")
    print("   3. 🎯 Sincronización de productos específicos")
    print("   4. 🤖 Sincronización automática")
    print("   5. 🔄 Mapeo de datos entre sistemas")
    
    print("\n📚 Documentación disponible:")
    print("   • NAVISION_INTEGRATION.md - Documentación completa")
    print("   • configurar_navision.py - Configurador interactivo")
    print("   • app.py - Aplicación web con interfaz de integración")
    
    print("\n🚀 Próximos pasos:")
    print("   1. Configurar credenciales reales en navision_config.json")
    print("   2. Ejecutar: python app.py")
    print("   3. Abrir: http://localhost:5000")
    print("   4. Ir a la sección 'Microsoft Navision'")
    print("   5. Configurar y probar integración")
    
    print("\n💡 Para soporte:")
    print("   • Consulte los logs para errores específicos")
    print("   • Verifique permisos de Business Central")
    print("   • Confirme configuración de autenticación")
    print("   • Revise documentación oficial de Microsoft")

def main():
    """Función principal de la demostración"""
    mostrar_banner()
    
    # Verificar archivos necesarios
    if not verificar_archivos():
        print("\n⚠️ Configure la integración primero antes de ejecutar la demostración.")
        return
    
    print("\n🎯 Ejecutando demostraciones...")
    
    demostraciones = [
        ("Conexión", demostrar_conexion_navision),
        ("Sincronización Manual", demostrar_sincronizacion_manual),
        ("Sincronización Específica", demostrar_sincronizacion_especifica),
        ("Automatización", demostrar_automatizacion),
        ("Mapeo de Datos", demostrar_mapping_datos)
    ]
    
    exitosos = 0
    for nombre, funcion in demostraciones:
        try:
            print(f"\n▶️ Ejecutando: {nombre}")
            if funcion():
                exitosos += 1
                print(f"✅ {nombre} - Completada exitosamente")
            else:
                print(f"❌ {nombre} - Falló")
        except Exception as e:
            print(f"❌ {nombre} - Error: {e}")
    
    print(f"\n📊 Resultado final: {exitosos}/{len(demostraciones)} demostraciones exitosas")
    
    mostrar_resumen_final()

if __name__ == "__main__":
    main()