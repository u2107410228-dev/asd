#!/usr/bin/env python3
"""
Script de inicio simplificado para el Sistema de Inventario v2.0
"""

import os
import sys
from pathlib import Path

def verificar_python():
    """Verificar versión de Python"""
    if sys.version_info < (3, 8):
        print("❌ Error: Se requiere Python 3.8 o superior")
        print(f"   Versión actual: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version} detectado")
    return True

def instalar_dependencias_basicas():
    """Instalar dependencias básicas"""
    dependencias_basicas = [
        "flask==3.0.0",
        "flask-sqlalchemy==3.1.1",
        "flask-login==0.6.3",
        "werkzeug==3.0.1",
        "wtforms==3.1.1"
    ]
    
    print("📦 Instalando dependencias básicas...")
    
    import subprocess
    for dep in dependencias_basicas:
        try:
            print(f"   Instalando {dep}...")
            subprocess.run([
                sys.executable, "-m", "pip", "install", dep
            ], check=True, capture_output=True)
            print(f"   ✅ {dep} instalado")
        except subprocess.CalledProcessError as e:
            print(f"   ⚠️ Error instalando {dep}: {e}")
    
    return True

def crear_estructura_basica():
    """Crear estructura básica de directorios"""
    print("📁 Creando estructura de directorios...")
    
    directorios = [
        "uploads",
        "uploads/productos",
        "backups",
        "logs",
        "static/icons",
        "templates/auth",
        "migrations"
    ]
    
    for directorio in directorios:
        Path(directorio).mkdir(parents=True, exist_ok=True)
        print(f"   ✅ {directorio}/")
    
    return True

def crear_base_datos_basica():
    """Crear base de datos básica"""
    print("🗄️ Creando base de datos...")
    
    import sqlite3
    from werkzeug.security import generate_password_hash
    
    # Crear base de datos
    conn = sqlite3.connect('inventario_v2.db')
    cursor = conn.cursor()
    
    # Crear tablas básicas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            rol TEXT DEFAULT 'operador',
            activo BOOLEAN DEFAULT 1,
            ultimo_acceso DATETIME,
            fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
            intentos_login INTEGER DEFAULT 0,
            bloqueado_hasta DATETIME
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categorias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT UNIQUE NOT NULL,
            descripcion TEXT,
            color_codigo TEXT DEFAULT '#007bff',
            activa BOOLEAN DEFAULT 1,
            fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS zonas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT UNIQUE NOT NULL,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            activa BOOLEAN DEFAULT 1,
            fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero TEXT UNIQUE NOT NULL,
            descripcion TEXT NOT NULL,
            categoria_id INTEGER,
            cantidad_actual INTEGER DEFAULT 0,
            cantidad_minima INTEGER DEFAULT 10,
            precio_unitario REAL DEFAULT 0.0,
            activo BOOLEAN DEFAULT 1,
            fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (categoria_id) REFERENCES categorias (id)
        )
    ''')
    
    # Insertar usuario administrador
    admin_password = generate_password_hash('admin123')
    cursor.execute('''
        INSERT OR IGNORE INTO usuarios 
        (username, email, password_hash, nombre, apellido, rol, activo)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('admin', 'admin@inventario.com', admin_password, 'Administrador', 'Sistema', 'admin', 1))
    
    # Insertar categorías
    categorias = [
        ('Electrónicos', 'Dispositivos electrónicos', '#007bff'),
        ('Alimentación', 'Productos alimenticios', '#28a745'),
        ('Textiles', 'Ropa y textiles', '#ffc107'),
        ('Limpieza', 'Productos de limpieza', '#17a2b8')
    ]
    
    for nombre, descripcion, color in categorias:
        cursor.execute('''
            INSERT OR IGNORE INTO categorias (nombre, descripcion, color_codigo)
            VALUES (?, ?, ?)
        ''', (nombre, descripcion, color))
    
    # Insertar zonas
    zonas = [
        ('A', 'Zona A - Entrada', 'Zona principal'),
        ('B', 'Zona B - Almacenamiento', 'Zona de storage'),
        ('C', 'Zona C - Expedición', 'Zona de salida')
    ]
    
    for codigo, nombre, descripcion in zonas:
        cursor.execute('''
            INSERT OR IGNORE INTO zonas (codigo, nombre, descripcion)
            VALUES (?, ?, ?)
        ''', (codigo, nombre, descripcion))
    
    conn.commit()
    conn.close()
    
    print("   ✅ Base de datos creada")
    return True

def crear_configuracion_basica():
    """Crear configuración básica"""
    print("⚙️ Creando configuración...")
    
    # Crear archivo de configuración básico
    with open('.env', 'w') as f:
        f.write('''# Configuración Sistema Inventario v2.0
SECRET_KEY=inventario_secreto_desarrollo_2024
DATABASE_URL=sqlite:///inventario_v2.db
FLASK_ENV=development
FLASK_DEBUG=1
''')
    
    print("   ✅ Configuración creada")
    return True

def main():
    """Función principal"""
    print("🚀 Sistema de Inventario v2.0 - Inicio Rápido")
    print("=" * 50)
    
    # Verificar Python
    if not verificar_python():
        sys.exit(1)
    
    # Instalar dependencias
    if not instalar_dependencias_basicas():
        print("⚠️ Advertencia: Algunas dependencias no se pudieron instalar")
    
    # Crear estructura
    if not crear_estructura_basica():
        print("❌ Error creando estructura")
        sys.exit(1)
    
    # Crear base de datos
    if not crear_base_datos_basica():
        print("❌ Error creando base de datos")
        sys.exit(1)
    
    # Crear configuración
    if not crear_configuracion_basica():
        print("❌ Error creando configuración")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("🎉 ¡INSTALACIÓN COMPLETADA!")
    print("=" * 50)
    print("📱 Para iniciar la aplicación:")
    print("   python app_v2_improved.py")
    print("🌐 URL: http://localhost:5000")
    print("👤 Usuario: admin")
    print("🔑 Contraseña: admin123")
    print("=" * 50)

if __name__ == "__main__":
    main()