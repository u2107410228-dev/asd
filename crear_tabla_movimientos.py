#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Crear tabla movimientos faltante en inventario_v2.db
"""

import sqlite3

def crear_tabla_movimientos():
    """Crear tabla movimientos en la base de datos"""
    try:
        conn = sqlite3.connect('inventario_v2.db')
        cursor = conn.cursor()
        
        # Crear tabla movimientos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS movimientos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                producto_id INTEGER NOT NULL,
                tipo_movimiento TEXT NOT NULL CHECK(tipo_movimiento IN ('entrada', 'salida', 'ajuste')),
                cantidad INTEGER NOT NULL,
                cantidad_anterior INTEGER DEFAULT 0,
                cantidad_nueva INTEGER NOT NULL,
                motivo TEXT,
                usuario_id INTEGER,
                fecha_movimiento DATETIME DEFAULT CURRENT_TIMESTAMP,
                referencia TEXT,
                observaciones TEXT,
                FOREIGN KEY (producto_id) REFERENCES productos (id),
                FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
            )
        ''')
        
        # Crear índices para mejorar rendimiento
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_movimientos_producto ON movimientos(producto_id)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_movimientos_fecha ON movimientos(fecha_movimiento)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_movimientos_tipo ON movimientos(tipo_movimiento)')
        
        # Insertar algunos datos de prueba
        cursor.execute('''
            INSERT INTO movimientos (producto_id, tipo_movimiento, cantidad, cantidad_anterior, cantidad_nueva, motivo, usuario_id)
            VALUES 
                (1, 'entrada', 10, 0, 10, 'Inventario inicial', 1),
                (2, 'entrada', 25, 0, 25, 'Inventario inicial', 1),
                (3, 'entrada', 5, 0, 5, 'Inventario inicial', 1),
                (1, 'salida', 3, 10, 7, 'Venta cliente', 1),
                (2, 'entrada', 5, 25, 30, 'Recepción lote', 1)
        ''')
        
        conn.commit()
        conn.close()
        
        print("✅ Tabla 'movimientos' creada exitosamente en inventario_v2.db")
        
    except Exception as e:
        print(f"❌ Error al crear tabla movimientos: {e}")

if __name__ == '__main__':
    crear_tabla_movimientos()
