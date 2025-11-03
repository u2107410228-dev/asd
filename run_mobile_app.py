#!/usr/bin/env python3
"""
Script simplificado para ejecutar la aplicación móvil
"""

import sys
import os

# Añadir el directorio actual al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Importar la aplicación móvil
try:
    from mobile_app import app
    
    print("📱 === APLICACIÓN MÓVIL DE INVENTARIO ===")
    print("🚀 Iniciando servidor...")
    print("🌐 URL: http://localhost:5001/mobile")
    print("👤 Usuario: admin | Contraseña: admin")
    print("📋 Funcionalidades disponibles:")
    print("   - Dashboard con estadísticas")
    print("   - Lista de productos")
    print("   - Registro de movimientos")
    print("   - Historial de movimientos")
    print("   - Detalle de productos")
    print("   - PWA (Progressive Web App)")
    print("=" * 50)
    
    # Ejecutar la aplicación
    app.run(debug=True, host='0.0.0.0', port=5001)
    
except ImportError as e:
    print(f"❌ Error de importación: {e}")
    print("💡 Asegúrate de que Flask esté instalado:")
    print("   pip install flask")
    
except Exception as e:
    print(f"❌ Error inesperado: {e}")
    print("💡 Verifica que la base de datos existe:")
    print("   python crear_bd_simple.py")