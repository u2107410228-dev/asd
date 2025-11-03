#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Instalador Automático del Sistema de Inventario
Instala todas las dependencias y configura el sistema automáticamente
"""

import os
import sys
import subprocess
import platform
import time
from pathlib import Path

def print_banner():
    """Muestra el banner de bienvenida"""
    print("=" * 60)
    print("🚀 INSTALADOR DEL SISTEMA DE INVENTARIO MULTIPLATAFORMA")
    print("=" * 60)
    print("📱 Funciona en Windows, Mac, Linux, móviles y tablets")
    print("🌐 Interfaz web moderna y responsive")
    print("💾 Base de datos SQLite (no requiere servidor)")
    print("=" * 60)

def check_python_version():
    """Verifica que la versión de Python sea compatible"""
    print("\n🔍 Verificando versión de Python...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Error: Se requiere Python 3.7 o superior")
        print(f"   Versión actual: {version.major}.{version.minor}.{version.micro}")
        print("   Descarga Python desde: https://www.python.org/downloads/")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
    return True

def install_dependencies():
    """Instala las dependencias necesarias"""
    print("\n📦 Instalando dependencias...")
    
    # Lista de paquetes requeridos
    packages = [
        "flask==2.3.3",
        "flask-sqlalchemy==3.0.5", 
        "pandas==2.0.3",
        "openpyxl==3.1.2",
        "werkzeug==2.3.7"
    ]
    
    success_count = 0
    
    for package in packages:
        print(f"   Instalando {package.split('==')[0]}...", end=" ")
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", package
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("✅")
            success_count += 1
        except subprocess.CalledProcessError:
            print("❌ Error")
            print(f"   Intenta instalar manualmente: pip install {package}")
    
    print(f"\n📊 Resumen: {success_count}/{len(packages)} paquetes instalados")
    return success_count == len(packages)

def create_directories():
    """Crea los directorios necesarios"""
    print("\n📁 Creando estructura de directorios...")
    
    directories = [
        "templates",
        "static",
        "static/css",
        "static/js", 
        "static/images",
        "uploads",
        "backups",
        "user_input_files"
    ]
    
    for directory in directories:
        try:
            Path(directory).mkdir(parents=True, exist_ok=True)
            print(f"   ✅ {directory}/")
        except Exception as e:
            print(f"   ❌ Error creando {directory}: {e}")
            return False
    
    return True

def setup_database():
    """Configura la base de datos inicial"""
    print("\n🗄️ Configurando base de datos...")
    
    try:
        print("   Creando estructura de la base de datos...")
        result = subprocess.run([
            sys.executable, "crear_base_datos_inventario.py"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("   ✅ Base de datos creada exitosamente")
            
            # Migrar datos existentes si los hay
            if Path("user_input_files").exists() and any(Path("user_input_files").glob("*.xlsx")):
                print("   📥 Migrando datos existentes...")
                migrate_result = subprocess.run([
                    sys.executable, "migrar_datos_existentes.py"
                ], capture_output=True, text=True)
                
                if migrate_result.returncode == 0:
                    print("   ✅ Datos migrados exitosamente")
                else:
                    print("   ⚠️ Algunos datos no pudieron migrarse")
            
            return True
        else:
            print("   ❌ Error creando la base de datos")
            print(f"   Error: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def create_startup_scripts():
    """Crea scripts de inicio para diferentes sistemas"""
    print("\n🔧 Creando scripts de inicio...")
    
    # Script para Windows
    if platform.system() == "Windows":
        start_script = """@echo off
echo 🚀 Iniciando Sistema de Inventario...
echo.
echo 🌐 La aplicación estará disponible en: http://localhost:5000
echo 👤 Usuario: admin | Contraseña: admin123
echo.
echo Presiona Ctrl+C para detener el servidor
echo.
python app.py
pause
"""
        with open("iniciar_inventario.bat", "w", encoding="utf-8") as f:
            f.write(start_script)
        print("   ✅ iniciar_inventario.bat (Windows)")
    
    # Script para Unix/Mac
    start_script_unix = """#!/bin/bash
echo "🚀 Iniciando Sistema de Inventario..."
echo ""
echo "🌐 La aplicación estará disponible en: http://localhost:5000"
echo "👤 Usuario: admin | Contraseña: admin123"
echo ""
echo "Presiona Ctrl+C para detener el servidor"
echo ""
python3 app.py
"""
    with open("iniciar_inventario.sh", "w", encoding="utf-8") as f:
        f.write(start_script_unix)
    
    # Hacer ejecutable en Unix/Mac
    if platform.system() != "Windows":
        os.chmod("iniciar_inventario.sh", 0o755)
        print("   ✅ iniciar_inventario.sh (Unix/Mac)")
    
    return True

def test_installation():
    """Prueba que la instalación funcione"""
    print("\n🧪 Probando la instalación...")
    
    try:
        # Importar módulos principales
        import flask
        import pandas
        import sqlite3
        print("   ✅ Todas las dependencias disponibles")
        
        # Verificar base de datos
        if Path("inventario.db").exists():
            print("   ✅ Base de datos creada")
            return True
        else:
            print("   ❌ Base de datos no encontrada")
            return False
            
    except ImportError as e:
        print(f"   ❌ Error de importación: {e}")
        return False

def show_completion_info():
    """Muestra la información de finalización"""
    print("\n" + "=" * 60)
    print("🎉 ¡INSTALACIÓN COMPLETADA EXITOSAMENTE!")
    print("=" * 60)
    
    print("\n📋 INFORMACIÓN DE ACCESO:")
    print("   🌐 URL: http://localhost:5000")
    print("   👤 Usuario: admin")
    print("   🔑 Contraseña: admin123")
    
    print("\n🚀 FORMAS DE INICIAR:")
    if platform.system() == "Windows":
        print("   • Doble clic en: iniciar_inventario.bat")
        print("   • O ejecutar: python app.py")
    else:
        print("   • Ejecutar: ./iniciar_inventario.sh")
        print("   • O ejecutar: python3 app.py")
    
    print("\n📱 ACCESO DESDE OTROS DISPOSITIVOS:")
    print("   • En la misma red: http://[IP_DEL_PC]:5000")
    print("   • Móvil: Usar el navegador web")
    print("   • Tablet: Interfaz táctil optimizada")
    
    print("\n📂 ARCHIVOS PRINCIPALES:")
    print("   • inventario.db - Base de datos")
    print("   • app.py - Aplicación web")
    print("   • templates/ - Plantillas HTML")
    print("   • README.md - Documentación completa")
    
    print("\n🎯 PRÓXIMOS PASOS:")
    print("   1. Inicia el sistema")
    print("   2. Inicia sesión con las credenciales")
    print("   3. Agrega tus productos")
    print("   4. ¡Disfruta de tu inventario digital!")
    
    print("\n💡 CONSEJOS:")
    print("   • El sistema guarda automáticamente")
    print("   • Realiza backups regulares de inventario.db")
    print("   • Lee README.md para funciones avanzadas")
    print("   • La interfaz es responsive (se adapta al tamaño de pantalla)")

def main():
    """Función principal del instalador"""
    print_banner()
    
    # Verificar Python
    if not check_python_version():
        print("\n❌ Instalación cancelada")
        input("Presiona Enter para salir...")
        return
    
    # Instalar dependencias
    if not install_dependencies():
        print("\n⚠️ Advertencia: Algunas dependencias no se instalaron")
        print("   El sistema puede funcionar parcialmente")
    
    # Crear directorios
    if not create_directories():
        print("\n❌ Error creando directorios")
        return
    
    # Configurar base de datos
    if not setup_database():
        print("\n❌ Error configurando la base de datos")
        return
    
    # Crear scripts de inicio
    create_startup_scripts()
    
    # Probar instalación
    if test_installation():
        print("\n✅ Prueba de instalación: EXITOSA")
        show_completion_info()
    else:
        print("\n⚠️ Prueba de instalación: PARCIAL")
        print("   El sistema puede necesitar ajustes manuales")
    
    print("\n" + "=" * 60)
    print("🎊 ¡Gracias por usar el Sistema de Inventario!")
    print("=" * 60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ Instalación cancelada por el usuario")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("   Contacta al administrador del sistema")
    
    input("\nPresiona Enter para salir...")