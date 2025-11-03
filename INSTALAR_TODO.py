#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
INSTALACIÓN COMPLETA Y AUTOMÁTICA DEL SISTEMA DE INVENTARIO
Ejecuta todos los pasos de instalación de una vez
"""

import os
import sys
import subprocess
import platform
import time

def print_banner():
    print("=" * 70)
    print("🚀 INSTALACIÓN COMPLETA DEL SISTEMA DE INVENTARIO")
    print("=" * 70)
    print("📱 Sistema multiplataforma (PC, tablet, móvil)")
    print("🌐 Interfaz web moderna y responsiva")
    print("💾 Base de datos SQLite (no requiere servidor)")
    print("🔄 Migración automática de datos Excel existente")
    print("=" * 70)

def ejecutar_comando(comando, descripcion):
    """Ejecuta un comando y muestra el resultado"""
    print(f"\n🔄 {descripcion}...")
    try:
        resultado = subprocess.run(
            comando, 
            shell=True, 
            capture_output=True, 
            text=True, 
            timeout=300
        )
        
        if resultado.returncode == 0:
            print(f"   ✅ {descripcion} - Completado")
            return True
        else:
            print(f"   ❌ {descripcion} - Error")
            if resultado.stderr:
                print(f"   Error: {resultado.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"   ⏰ {descripcion} - Timeout")
        return False
    except Exception as e:
        print(f"   ❌ {descripcion} - Excepción: {e}")
        return False

def verificar_archivos():
    """Verifica que todos los archivos necesarios estén presentes"""
    print("\n📋 Verificando archivos del sistema...")
    
    archivos_requeridos = [
        'crear_base_datos_simple.py',
        'migrar_datos_existentes.py',
        'app.py',
        'requirements.txt'
    ]
    
    archivos_opcionales = [
        'templates/base.html',
        'templates/dashboard.html',
        'templates/productos.html'
    ]
    
    archivos_presentes = 0
    
    for archivo in archivos_requeridos:
        if os.path.exists(archivo):
            print(f"   ✅ {archivo}")
            archivos_presentes += 1
        else:
            print(f"   ❌ {archivo} - FALTANTE")
    
    for archivo in archivos_opcionales:
        if os.path.exists(archivo):
            print(f"   ✅ {archivo}")
        else:
            print(f"   ⚠️ {archivo} - Opcional")
    
    return archivos_presentes == len(archivos_requeridos)

def main():
    """Función principal de instalación completa"""
    print_banner()
    
    # Verificar archivos
    if not verificar_archivos():
        print("\n❌ Faltan archivos necesarios para la instalación")
        print("   Asegúrate de tener todos los archivos del sistema")
        return False
    
    print("\n🚀 INICIANDO INSTALACIÓN AUTOMÁTICA...")
    
    # Paso 1: Instalar dependencias
    if not ejecutar_comando(
        "pip install -r requirements.txt",
        "Instalando dependencias de Python"
    ):
        print("\n⚠️ Advertencia: Algunas dependencias no se instalaron")
        print("   Intenta instalar manualmente: pip install -r requirements.txt")
    
    # Paso 2: Crear base de datos
    if not ejecutar_comando(
        "python crear_base_datos_simple.py",
        "Creando estructura de base de datos"
    ):
        print("\n❌ Error creando la base de datos")
        return False
    
    # Paso 3: Migrar datos existentes (si existen)
    if os.path.exists("user_input_files") and any(os.listdir("user_input_files")):
        print("\n📥 Datos existentes encontrados, migrando...")
        ejecutar_comando(
            "python migrar_datos_existentes.py",
            "Migrando datos desde archivos Excel"
        )
    else:
        print("\n📝 No se encontraron datos existentes, creando productos de demo...")
        ejecutar_comando(
            "python demo_productos.py",
            "Creando productos de demostración"
        )
    
    # Paso 4: Crear scripts de inicio
    crear_scripts_inicio()
    
    # Paso 5: Verificación final
    if verificar_instalacion():
        mostrar_instrucciones_finales()
        return True
    else:
        print("\n❌ La instalación no se completó correctamente")
        return False

def crear_scripts_inicio():
    """Crea scripts de inicio para diferentes sistemas"""
    print("\n📝 Creando scripts de inicio...")
    
    # Script para Windows
    if platform.system() == "Windows":
        script_windows = """@echo off
title Sistema de Inventario
echo.
echo ================================================
echo    SISTEMA DE CONTROL DE INVENTARIO
echo ================================================
echo.
echo La aplicación estará disponible en: http://localhost:5000
echo Usuario: admin | Contraseña: admin123
echo.
echo Para acceder desde otros dispositivos en la red:
echo http://[IP_DE_TU_PC]:5000
echo.
echo Presiona Ctrl+C para detener el servidor
echo ================================================
echo.
python app.py
if errorlevel 1 (
    echo.
    echo Error al iniciar la aplicación
    echo Asegúrate de tener Python instalado
    pause
)
"""
        with open("INICIAR_INVENTARIO.bat", "w", encoding="utf-8") as f:
            f.write(script_windows)
        print("   ✅ INICIAR_INVENTARIO.bat (Windows)")
    
    # Script para Unix/Mac
    script_unix = """#!/bin/bash
echo "================================================"
echo "    SISTEMA DE CONTROL DE INVENTARIO"
echo "================================================"
echo ""
echo "La aplicación estará disponible en: http://localhost:5000"
echo "Usuario: admin | Contraseña: admin123"
echo ""
echo "Para acceder desde otros dispositivos en la red:"
echo "http://$(hostname -I | cut -d' ' -f1):5000"
echo ""
echo "Presiona Ctrl+C para detener el servidor"
echo "================================================"
echo ""
python3 app.py
"""
    with open("iniciar_inventario.sh", "w", encoding="utf-8") as f:
        f.write(script_unix)
    
    # Hacer ejecutable en Unix/Mac
    if platform.system() != "Windows":
        os.chmod("iniciar_inventario.sh", 0o755)
        print("   ✅ iniciar_inventario.sh (Unix/Mac/Linux)")

def verificar_instalacion():
    """Verifica que la instalación sea exitosa"""
    print("\n🔍 Verificando instalación...")
    
    # Verificar base de datos
    if not os.path.exists("inventario.db"):
        print("   ❌ Base de datos no encontrada")
        return False
    
    # Verificar que la base de datos tenga tablas
    try:
        import sqlite3
        conn = sqlite3.connect("inventario.db")
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tablas = cursor.fetchall()
        conn.close()
        
        if len(tablas) >= 5:  # Al menos las tablas principales
            print("   ✅ Base de datos configurada correctamente")
            return True
        else:
            print("   ❌ Base de datos incompleta")
            return False
            
    except Exception as e:
        print(f"   ❌ Error verificando base de datos: {e}")
        return False

def mostrar_instrucciones_finales():
    """Muestra las instrucciones finales"""
    print("\n" + "=" * 70)
    print("🎉 ¡INSTALACIÓN COMPLETADA EXITOSAMENTE!")
    print("=" * 70)
    
    print("\n🚀 FORMAS DE INICIAR EL SISTEMA:")
    
    if platform.system() == "Windows":
        print("   🎯 MÉTODO RECOMENDADO (Windows):")
        print("      • Doble clic en: INICIAR_INVENTARIO.bat")
        print("")
        print("   🔧 MÉTODO MANUAL (Windows):")
        print("      • Abrir CMD en esta carpeta")
        print("      • Ejecutar: python app.py")
    else:
        print("   🎯 MÉTODO RECOMENDADO (Mac/Linux):")
        print("      • Ejecutar en terminal: ./iniciar_inventario.sh")
        print("")
        print("   🔧 MÉTODO MANUAL (Mac/Linux):")
        print("      • Ejecutar en terminal: python3 app.py")
    
    print("\n🌐 ACCESO AL SISTEMA:")
    print("   • URL local: http://localhost:5000")
    print("   • Usuario: admin")
    print("   • Contraseña: admin123")
    
    print("\n📱 ACCESO DESDE OTROS DISPOSITIVOS:")
    print("   • En la misma red: http://[IP_DE_TU_PC]:5000")
    print("   • Móvil: Abrir navegador y escribir la IP")
    print("   • Tablet: Interfaz táctil optimizada")
    
    print("\n📁 ARCHIVOS IMPORTANTES:")
    print("   • inventario.db - Base de datos (¡Hacer backup!)")
    print("   • README.md - Documentación completa")
    print("   • templates/ - Plantillas de la interfaz")
    
    print("\n💡 CONSEJOS DE USO:")
    print("   • El sistema guarda automáticamente")
    print("   • Realiza backups regulares de inventario.db")
    print("   • La interfaz es responsive (se adapta al dispositivo)")
    print("   • Puedes migrar tus datos Excel existentes")
    
    print("\n🔗 INTEGRACIÓN CON NAVISION:")
    print("   • Configurar: python configurar_navision.py")
    print("   • Web: Ir a sección 'Microsoft Navision' en la interfaz")
    print("   • Documentación: NAVISION_INTEGRATION.md")
    print("   • Tipos: Business Central Online/On-Premises/Inventory Visibility")
    print("   • Sincronización bidireccional automática o manual")
    
    print("\n🎯 PRÓXIMOS PASOS:")
    print("   1. Inicia el sistema usando uno de los métodos arriba")
    print("   2. Abre tu navegador en http://localhost:5000")
    print("   3. Inicia sesión con admin/admin123")
    print("   4. Explora las funcionalidades")
    print("   5. ¡Disfruta de tu inventario digital!")
    
    print("\n" + "=" * 70)
    print("📞 SOPORTE:")
    print("   • Lee README.md para documentación completa")
    print("   • Consulta NAVISION_INTEGRATION.md para integración con Navision")
    print("   • Ejecuta python configurar_navision.py para configurar integración")
    print("   • Todos los archivos incluyen comentarios")
    print("   • Sistema diseñado para ser intuitivo")
    print("=" * 70)

if __name__ == "__main__":
    try:
        exito = main()
        if exito:
            print("\n✨ ¡Gracias por usar el Sistema de Inventario!")
            print("🎊 ¡Que disfrutes gestionando tu inventario!")
        else:
            print("\n❌ Instalación incompleta")
            print("💬 Revisa los errores arriba o consulta README.md")
            
    except KeyboardInterrupt:
        print("\n\n⚠️ Instalación cancelada por el usuario")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("💬 Consulta README.md para más información")
    
    input("\nPresiona Enter para salir...")