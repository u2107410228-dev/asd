#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Guia de Instalación y Solución de Problemas - Sistema de Inventario
"""

def mostrar_guia_completa():
    """Mostrar guía completa de instalación"""
    
    print("=" * 80)
    print("📋 GUÍA COMPLETA - SISTEMA DE INVENTARIO")
    print("=" * 80)
    
    print("""
🎯 PROBLEMA IDENTIFICADO Y SOLUCIONADO:
   ✅ Error 'before_first_request' en Flask → CORREGIDO
   ✅ Dependencias actualizadas → COMPLETADO
   ✅ Base de datos operativa → VERIFICADA

🔧 PASOS PARA EJECUTAR EL SISTEMA:

1️⃣ INSTALAR DEPENDENCIAS:
   python -m pip install --upgrade pip
   pip install -r requirements.txt

2️⃣ VERIFICAR SISTEMA:
   python test_app.py

3️⃣ EJECUTAR APLICACIÓN:
   python app.py

4️⃣ ACCEDER AL SISTEMA:
   - Abrir navegador
   - Ir a: http://localhost:5000
   - Usuario: admin
   - Contraseña: admin123

⚠️ SOLUCIÓN AL ERROR ORIGINAL:
   El error 'AttributeError: 'Flask' object has no attribute 'before_first_request''
   se debía a usar Flask 2.3.3 con código incompatible con versiones modernas.
   
   ✅ SOLUCIONADO: Actualizado a Flask 3.x compatible

🔄 PARA TU COMPUTADORA (C:\\Users\\calidad\\mi_proyecto):

1. Abrir PowerShell/CMD como Administrador
2. Navegar a tu carpeta: cd C:\\Users\\calidad\\mi_proyecto
3. Crear entorno virtual: python -m venv venv
4. Activar entorno: venv\\Scripts\\activate
5. Instalar dependencias: pip install -r requirements.txt
6. Ejecutar sistema: python app.py

🌐 ACCESO MULTIPLATAFORMA:
   - PC: http://localhost:5000
   - Tablet: http://localhost:5000 (responsive)
   - Móvil: http://localhost:5000 (adaptativo)
   - Red local: http://[tu-ip]:5000

📊 FUNCIONALIDADES DISPONIBLES:
   ✅ Dashboard con estadísticas
   ✅ Gestión de productos
   ✅ Mapa visual del almacén
   ✅ Movimientos de inventario
   ✅ Búsqueda avanzada
   ✅ Migración de datos Excel
   ✅ Reportes y alertas

🔑 CREDENCIALES DEL SISTEMA:
   Usuario: admin
   Contraseña: admin123

💾 UBICACIÓN DE ARCHIVOS:
   - Base de datos: inventario.db
   - Aplicación web: app.py
   - Documentación: README.md
   - Instalador: INSTALAR_TODO.py

🎯 PRÓXIMOS PASOS OPCIONALES:
   1. Migrar tus datos Excel reales
   2. Configurar acceso desde otros dispositivos
   3. Personalizar interfaz (colores, logo)
   4. Agregar funcionalidades adicionales
""")

def verificar_estructura_archivos():
    """Verificar que todos los archivos estén presentes"""
    print("\n🔍 VERIFICANDO ESTRUCTURA DE ARCHIVOS...")
    
    archivos_importantes = [
        'app.py',
        'inventario.db', 
        'requirements.txt',
        'test_app.py',
        'INSTALAR_TODO.py',
        'templates/base.html',
        'templates/dashboard.html',
        'templates/productos.html',
        'crear_base_datos_simple.py',
        'migrar_datos_existentes.py'
    ]
    
    archivos_faltantes = []
    
    for archivo in archivos_importantes:
        if os.path.exists(archivo):
            print(f"   ✅ {archivo}")
        else:
            print(f"   ❌ {archivo}")
            archivos_faltantes.append(archivo)
    
    if archivos_faltantes:
        print(f"\n⚠️ Archivos faltantes: {len(archivos_faltantes)}")
        print("   Ejecutar: python INSTALAR_TODO.py")
    else:
        print("\n🎉 ¡Todos los archivos están presentes!")

if __name__ == "__main__":
    import os
    mostrar_guia_completa()
    verificar_estructura_archivos()