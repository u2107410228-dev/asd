#!/usr/bin/env python3
"""
Script simple para crear base de datos básica sin importaciones externas
"""

import sqlite3
import os
import random
from datetime import datetime, timedelta

def crear_base_datos():
    """Crea la base de datos básica con estructura mínima"""
    
    # Eliminar base de datos existente
    if os.path.exists('inventario.db'):
        os.remove('inventario.db')
    
    print("📦 Creando base de datos...")
    
    conn = sqlite3.connect('inventario.db')
    conn.row_factory = sqlite3.Row
    
    try:
        # Crear estructura básica
        conn.execute('''CREATE TABLE categorias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            descripcion TEXT,
            activa BOOLEAN DEFAULT 1,
            color_codigo TEXT DEFAULT '#007bff'
        )''')
        
        conn.execute('''CREATE TABLE zonas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            activa BOOLEAN DEFAULT 1
        )''')
        
        conn.execute('''CREATE TABLE productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero TEXT NOT NULL UNIQUE,
            descripcion TEXT NOT NULL,
            categoria_id INTEGER,
            cantidad_actual INTEGER DEFAULT 0,
            cantidad_minima INTEGER DEFAULT 10,
            precio_unitario DECIMAL(10,2) DEFAULT 0,
            activo BOOLEAN DEFAULT 1
        )''')
        
        conn.execute('''CREATE TABLE movimientos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER NOT NULL,
            tipo_movimiento TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            motivo TEXT,
            usuario TEXT DEFAULT 'Sistema',
            fecha_movimiento TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )''')
        
        # Insertar datos básicos
        categorias = [
            ('ELECTRONICS', 'Equipos Electrónicos', '#007bff'),
            ('ALIMENTACION', 'Productos Alimenticios', '#28a745'),
            ('TEXTILES', 'Ropa y Textiles', '#ffc107'),
            ('LIMPIEZA', 'Productos de Limpieza', '#17a2b8')
        ]
        
        for nombre, descripcion, color in categorias:
            conn.execute(
                'INSERT INTO categorias (nombre, descripcion, color_codigo) VALUES (?, ?, ?)',
                (nombre, descripcion, color)
            )
        
        zonas = [('A', 'Zona Norte'), ('B', 'Zona Sur'), ('C', 'Zona Este')]
        for codigo, nombre in zonas:
            conn.execute(
                'INSERT INTO zonas (codigo, nombre, descripcion) VALUES (?, ?, ?)',
                (codigo, nombre, f'Descripción zona {nombre}')
            )
        
        # Productos
        productos = [
            ('ELC001', 'Smartphone Samsung Galaxy', 1, 50, 5, 399.99),
            ('ELC002', 'Laptop HP Pavilion', 1, 25, 3, 799.50),
            ('ALI001', 'Aceite de Oliva 1L', 2, 200, 20, 12.99),
            ('ALI002', 'Arroz Integral 5kg', 2, 80, 15, 8.50),
            ('TEX001', 'Camisetas algodón', 3, 150, 20, 15.90),
            ('LIM001', 'Detergente multiusos', 4, 120, 15, 5.25)
        ]
        
        for numero, descripcion, cat_id, stock, minimo, precio in productos:
            conn.execute(
                'INSERT INTO productos (numero, descripcion, categoria_id, cantidad_actual, cantidad_minima, precio_unitario) VALUES (?, ?, ?, ?, ?, ?)',
                (numero, descripcion, cat_id, stock, minimo, precio)
            )
        
        conn.commit()
        print("✅ Base de datos creada exitosamente!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == '__main__':
    crear_base_datos()