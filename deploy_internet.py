#!/usr/bin/env python3
"""
Script para desplegar el Sistema de Inventario v2.0 en Internet
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    print("🌐 DESPLEGANDO SISTEMA DE INVENTARIO v2.0 EN INTERNET")
    print("=" * 60)
    
    # Verificar que estamos en el directorio correcto
    if not Path('app_simple.py').exists():
        print("❌ Error: No se encuentra app_simple.py en el directorio actual")
        sys.exit(1)
    
    print("✅ Aplicación Flask encontrada")
    print("✅ Configuración: host='0.0.0.0' (accesible desde internet)")
    print("✅ Puerto: 5000")
    print("✅ Base de datos: SQLite")
    
    print("\n🚀 Iniciando servidor en modo accesible desde internet...")
    print("📱 URL de acceso: (se mostrará al iniciar)")
    print("👤 Credenciales: admin / admin123")
    print("⚠️  ADVERTENCIA: Este servidor es para desarrollo/pruebas")
    print("⚠️  Para producción, use un servidor WSGI como Gunicorn")
    print("=" * 60)
    
    # Iniciar la aplicación Flask
    try:
        os.system('python app_simple.py')
    except KeyboardInterrupt:
        print("\n👋 Servidor detenido por el usuario")
    except Exception as e:
        print(f"❌ Error al iniciar servidor: {e}")

if __name__ == '__main__':
    main()