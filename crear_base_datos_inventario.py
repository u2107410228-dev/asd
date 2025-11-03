#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Control de Inventario Multiplataforma
Crea la base de datos SQLite y la aplicación web Flask
"""

import sqlite3
import os
import json
import hashlib
from datetime import datetime
from pathlib import Path

def crear_base_datos():
    """Crea la estructura de la base de datos"""
    
    # Conectar a SQLite (multiplataforma)
    conn = sqlite3.connect('inventario.db')
    cursor = conn.cursor()
    
    print("🏗️ Creando estructura de base de datos...")
    
    # 1. Tabla de zonas del almacén
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS zonas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo VARCHAR(10) UNIQUE NOT NULL,
        nombre VARCHAR(100) NOT NULL,
        descripcion TEXT,
        plano_referencia TEXT,
        activa BOOLEAN DEFAULT 1,
        fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # 2. Tabla de estanterías
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS estanterias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        zona_id INTEGER,
        codigo_estante VARCHAR(50) NOT NULL,
        nombre VARCHAR(100),
        columnas INTEGER DEFAULT 5,
        niveles INTEGER DEFAULT 4,
        descripcion TEXT,
        activa BOOLEAN DEFAULT 1,
        fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (zona_id) REFERENCES zonas (id),
        UNIQUE(zona_id, codigo_estante)
    )
    ''')
    
    # 3. Tabla de ubicaciones
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS ubicaciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        estanteria_id INTEGER,
        columna INTEGER NOT NULL,
        nivel INTEGER NOT NULL,
        codigo_completo VARCHAR(50) UNIQUE NOT NULL,
        disponible BOOLEAN DEFAULT 1,
        capacidad_maxima INTEGER DEFAULT 100,
        descripcion TEXT,
        FOREIGN KEY (estanteria_id) REFERENCES estanterias (id)
    )
    ''')
    
    # 4. Tabla de categorías
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS categorias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre VARCHAR(100) UNIQUE NOT NULL,
        descripcion TEXT,
        color_codigo VARCHAR(7)
        activa BOOLEAN DEFAULT 1,
        fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # 5. Tabla principal de productos
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        numero VARCHAR(50) UNIQUE NOT NULL,
        descripcion TEXT NOT NULL,
        categoria_id INTEGER,
        ubicacion_id INTEGER,
        cantidad_actual INTEGER DEFAULT 0,
        cantidad_minima INTEGER DEFAULT 0,
        cantidad_maxima INTEGER DEFAULT 1000,
        unidad_medida VARCHAR(20) DEFAULT 'UNIDAD',
        precio_unitario DECIMAL(10,2) DEFAULT 0,
        proveedor VARCHAR(100),
        fecha_ultimo_movimiento TIMESTAMP,
        activo BOOLEAN DEFAULT 1,
        observaciones TEXT,
        foto_principal TEXT,
        fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (categoria_id) REFERENCES categorias (id),
        FOREIGN KEY (ubicacion_id) REFERENCES ubicaciones (id)
    )
    ''')
    
    # 6. Tabla de movimientos/inventario
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS movimientos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        producto_id INTEGER NOT NULL,
        tipo_movimiento VARCHAR(20) NOT NULL
        cantidad INTEGER NOT NULL,
        cantidad_anterior INTEGER,
        cantidad_nueva INTEGER,
        ubicacion_origen_id INTEGER,
        ubicacion_destino_id INTEGER,
        motivo TEXT,
        usuario VARCHAR(50),
        fecha_movimiento TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        documento_referencia VARCHAR(100),
        notas TEXT,
        FOREIGN KEY (producto_id) REFERENCES productos (id),
        FOREIGN KEY (ubicacion_origen_id) REFERENCES ubicaciones (id),
        FOREIGN KEY (ubicacion_destino_id) REFERENCES ubicaciones (id)
    )
    ''')
    
    # 7. Tabla de usuarios
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username VARCHAR(50) UNIQUE NOT NULL,
        nombre VARCHAR(100) NOT NULL,
        email VARCHAR(100) UNIQUE,
        password_hash VARCHAR(255) NOT NULL,
        rol VARCHAR(20) DEFAULT 'OPERADOR'
        activo BOOLEAN DEFAULT 1,
        ultimo_acceso TIMESTAMP,
        fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # 8. Tabla de fotos/imágenes
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS fotos_productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        producto_id INTEGER,
        nombre_archivo VARCHAR(255) NOT NULL,
        ruta_archivo TEXT NOT NULL,
        descripcion TEXT,
        es_principal BOOLEAN DEFAULT 0,
        fecha_subida TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (producto_id) REFERENCES productos (id)
    )
    ''')
    
    # 9. Tabla de configuración
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS configuracion (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        clave VARCHAR(100) UNIQUE NOT NULL,
        valor TEXT,
        descripcion TEXT,
        tipo_dato VARCHAR(20) DEFAULT 'STRING',
        fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # 10. Índices para mejorar rendimiento
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_productos_numero ON productos(numero)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_productos_descripcion ON productos(descripcion)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_movimientos_producto ON movimientos(producto_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_movimientos_fecha ON movimientos(fecha_movimiento)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_ubicaciones_codigo ON ubicaciones(codigo_completo)')
    
    # Insertar datos iniciales
    
    # Zonas del almacén
    zonas_iniciales = [
        ('B1', 'Zona B1', 'Zona principal de almacén B1', None),
        ('B2', 'Zona B2', 'Zona secundaria de almacén B2', None),
        ('C1', 'Zona C1', 'Zona principal de almacén C1', None),
        ('C2', 'Zona C2', 'Zona secundaria de almacén C2', None),
        ('D1', 'Zona D1', 'Zona principal de almacén D1', None),
        ('D2', 'Zona D2', 'Zona secundaria de almacén D2', None)
    ]
    
    cursor.executemany('''
    INSERT OR IGNORE INTO zonas (codigo, nombre, descripcion) 
    VALUES (?, ?, ?)
    ''', zonas_iniciales)
    
    # Categorías de productos
    categorias_iniciales = [
        ('Válvulas', 'Válvulas de различные tipos', '#FF6B6B'),
        ('Tornillería', 'Tornillos, tuercas y elementos de fijación', '#4ECDC4'),
        ('Bombas', 'Bombas y equipos de bombeo', '#45B7D1'),
        ('Accesorios', 'Accesorios y repuestos', '#96CEB4'),
        ('Herramientas', 'Herramientas y equipos', '#FECA57'),
        ('Eléctrico', 'Material eléctrico', '#FF9FF3'),
        ('Otros', 'Productos varios', '#A8E6CF')
    ]
    
    cursor.executemany('''
    INSERT OR IGNORE INTO categorias (nombre, descripcion, color_codigo) 
    VALUES (?, ?, ?)
    ''', categorias_iniciales)
    
    # Usuario administrador por defecto
    admin_password = hashlib.sha256('admin123'.encode()).hexdigest()
    cursor.execute('''
    INSERT OR IGNORE INTO usuarios (username, nombre, email, password_hash, rol) 
    VALUES ('admin', 'Administrador', 'admin@empresa.com', ?, 'ADMIN')
    ''', (admin_password,))
    
    # Configuración inicial
    config_inicial = [
        ('empresa_nombre', 'Mi Empresa', 'Nombre de la empresa', 'STRING'),
        ('empresa_direccion', '', 'Dirección de la empresa', 'STRING'),
        ('alerta_stock_minimo', '1', 'Activar alertas de stock mínimo', 'BOOLEAN'),
        ('backup_automatico', '1', 'Backup automático diario', 'BOOLEAN'),
        ('idioma', 'es', 'Idioma del sistema', 'STRING')
    ]
    
    cursor.executemany('''
    INSERT OR IGNORE INTO configuracion (clave, valor, descripcion, tipo_dato) 
    VALUES (?, ?, ?, ?)
    ''', config_inicial)
    
    conn.commit()
    conn.close()
    
    print("✅ Base de datos creada exitosamente!")
    print("📊 Estructura completa:")
    print("   - Zonas del almacén (B1, B2, C1, C2, D1, D2)")
    print("   - Sistema de estanterías y ubicaciones")
    print("   - Gestión de productos y categorías")
    print("   - Control de movimientos e inventario")
    print("   - Sistema de usuarios y permisos")
    print("   - Gestión de fotos/imágenes")
    print("   - Configuración personalizable")

def generar_estanterias_automaticamente():
    """Genera la estructura de estanterías basada en los datos existentes"""
    conn = sqlite3.connect('inventario.db')
    cursor = conn.cursor()
    
    print("\n🏗️ Generando estructura de estanterías...")
    
    # Obtener las zonas
    cursor.execute('SELECT id, codigo FROM zonas')
    zonas = {codigo: id_zona for id_zona, codigo in cursor.fetchall()}
    
    # Generar estanterías para cada zona
    estanterias_por_zona = {
        'B1': list(range(1, 16)),  # B1-1 a B1-15
        'B2': list(range(1, 16)),  # B2-1 a B2-15
        'C1': list(range(1, 11)),  # C1-1 a C1-10
        'C2': list(range(1, 11)),  # C2-1 a C2-10
        'D1': list(range(1, 11)),  # D1-1 a D1-10
        'D2': list(range(1, 11))   # D2-1 a D2-10
    }
    
    estanterias_creadas = 0
    
    for zona_codigo, numeros_estante in estanterias_por_zona.items():
        zona_id = zonas[zona_codigo]
        
        for numero in numeros_estante:
            codigo_estante = f"{zona_codigo}-{numero}"
            
            # Verificar si ya existe
            cursor.execute('SELECT id FROM estanterias WHERE zona_id = ? AND codigo_estante = ?', 
                          (zona_id, codigo_estante))
            
            if not cursor.fetchone():
                cursor.execute('''
                INSERT INTO estanterias (zona_id, codigo_estante, nombre, columnas, niveles)
                VALUES (?, ?, ?, ?, ?)
                ''', (zona_id, codigo_estante, f'Estantería {codigo_estante}', 5, 4))
                estanterias_creadas += 1
    
    conn.commit()
    conn.close()
    
    print(f"✅ Creadas {estanterias_creadas} estanterías automáticamente")

def main():
    """Función principal"""
    print("🚀 SISTEMA DE CONTROL DE INVENTARIO MULTIPLATAFORMA")
    print("=" * 55)
    
    crear_base_datos()
    generar_estanterias_automaticamente()
    
    print("\n🎉 ¡BASE DE DATOS LISTA PARA USAR!")
    print("\n📋 Archivos creados:")
    print("   - inventario.db (Base de datos SQLite)")
    print("\n🔐 Credenciales por defecto:")
    print("   - Usuario: admin")
    print("   - Contraseña: admin123")
    print("\n💡 Próximos pasos:")
    print("   1. Ejecutar: python migrar_datos_existentes.py")
    print("   2. Ejecutar: python app.py")
    print("   3. Abrir navegador en: http://localhost:5000")

if __name__ == "__main__":
    main()