#!/usr/bin/env python3
"""
Script para crear y poblar la base de datos de inventario con datos de prueba
"""

import sqlite3
import os
from datetime import datetime, timedelta
import random

def crear_base_datos():
    """Crea la base de datos con estructura y datos de prueba"""
    
    # Eliminar base de datos existente si existe
    if os.path.exists('inventario.db'):
        os.remove('inventario.db')
    
    conn = sqlite3.connect('inventario.db')
    conn.row_factory = sqlite3.Row
    
    # Crear tablas
    conn.execute('''CREATE TABLE categorias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL UNIQUE,
        descripcion TEXT,
        activa BOOLEAN DEFAULT 1,
        color_codigo TEXT DEFAULT '#007bff',
        fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    conn.execute('''CREATE TABLE zonas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT NOT NULL UNIQUE,
        nombre TEXT NOT NULL,
        descripcion TEXT,
        activa BOOLEAN DEFAULT 1,
        fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    conn.execute('''CREATE TABLE estanterias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        zona_id INTEGER NOT NULL,
        codigo TEXT NOT NULL,
        numero_niveles INTEGER DEFAULT 3,
        activa BOOLEAN DEFAULT 1,
        FOREIGN KEY (zona_id) REFERENCES zonas (id),
        UNIQUE (zona_id, codigo)
    )''')
    
    conn.execute('''CREATE TABLE ubicaciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        estanteria_id INTEGER NOT NULL,
        nivel INTEGER NOT NULL,
        posicion TEXT NOT NULL,
        capacidad INTEGER DEFAULT 100,
        activa BOOLEAN DEFAULT 1,
        FOREIGN KEY (estanteria_id) REFERENCES estanterias (id),
        UNIQUE (estanteria_id, nivel, posicion)
    )''')
    
    conn.execute('''CREATE TABLE productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        numero TEXT NOT NULL UNIQUE,
        descripcion TEXT NOT NULL,
        categoria_id INTEGER,
        ubicacion_id INTEGER,
        cantidad_actual INTEGER DEFAULT 0,
        cantidad_minima INTEGER DEFAULT 10,
        precio_unitario DECIMAL(10,2),
        unidad_medida TEXT DEFAULT 'UNIDAD',
        activo BOOLEAN DEFAULT 1,
        fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        fecha_modificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (categoria_id) REFERENCES categorias (id),
        FOREIGN KEY (ubicacion_id) REFERENCES ubicaciones (id)
    )''')
    
    conn.execute('''CREATE TABLE movimientos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        producto_id INTEGER NOT NULL,
        tipo_movimiento TEXT NOT NULL CHECK (tipo_movimiento IN ('ENTRADA', 'SALIDA', 'AJUSTE')),
        cantidad INTEGER NOT NULL,
        motivo TEXT,
        usuario TEXT DEFAULT 'Sistema',
        documento_referencia TEXT,
        fecha_movimiento TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        ubicacion_origen_id INTEGER,
        ubicacion_destino_id INTEGER,
        FOREIGN KEY (producto_id) REFERENCES productos (id),
        FOREIGN KEY (ubicacion_origen_id) REFERENCES ubicaciones (id),
        FOREIGN KEY (ubicacion_destino_id) REFERENCES ubicaciones (id)
    )''')
    
    conn.execute('''CREATE TABLE configuracion (
        clave TEXT PRIMARY KEY,
        valor TEXT,
        descripcion TEXT,
        fecha_modificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Insertar datos de prueba
    print("📦 Insertando datos de prueba...")
    
    # Categorías
    categorias = [
        ('ELECTRONICS', 'Equipos Electrónicos', '#007bff'),
        ('ALIMENTACION', 'Productos Alimenticios', '#28a745'),
        ('TEXTILES', 'Ropa y Textiles', '#ffc107'),
        ('LIMPIEZA', 'Productos de Limpieza', '#17a2b8'),
        ('HIGIENE', 'Productos de Higiene', '#6f42c1')
    ]
    
    for nombre, descripcion, color in categorias:
        conn.execute(
            'INSERT INTO categorias (nombre, descripcion, color_codigo) VALUES (?, ?, ?)',
            (nombre, descripcion, color)
        )
    
    # Zonas
    zonas = [
        ('A', 'Zona Norte', 'Zona principal norte del almacén'),
        ('B', 'Zona Sur', 'Zona principal sur del almacén'),
        ('C', 'Zona Este', 'Zona lateral este'),
        ('D', 'Zona Oeste', 'Zona lateral oeste')
    ]
    
    for codigo, nombre, descripcion in zonas:
        conn.execute(
            'INSERT INTO zonas (codigo, nombre, descripcion) VALUES (?, ?, ?)',
            (codigo, nombre, descripcion)
        )
    
    # Estanterías y ubicaciones
    for zona_codigo in ['A', 'B', 'C', 'D']:
        zona = conn.execute('SELECT id FROM zonas WHERE codigo = ?', (zona_codigo,)).fetchone()
        zona_id = zona['id']
        
        for estanteria_num in range(1, 6):  # 5 estanterías por zona
            estanteria_codigo = f"{zona_codigo}{estanteria_num}"
            conn.execute(
                'INSERT INTO estanterias (zona_id, codigo, numero_niveles) VALUES (?, ?, ?)',
                (zona_id, estanteria_codigo, 4)
            )
            
            # Obtener ID de estantería recién creada
            estanteria = conn.execute(
                'SELECT id FROM estanterias WHERE zona_id = ? AND codigo = ?',
                (zona_id, estanteria_codigo)
            ).fetchone()
            estanteria_id = estanteria['id']
            
            # Crear ubicaciones (4 niveles x 5 posiciones)
            for nivel in range(1, 5):
                for posicion in range(1, 6):
                    conn.execute(
                        'INSERT INTO ubicaciones (estanteria_id, nivel, posicion) VALUES (?, ?, ?)',
                        (estanteria_id, nivel, f"{posicion}")
                    )
    
    # Productos de prueba
    productos_prueba = [
        ('ELC001', 'Smartphone Samsung Galaxy', 'ELECTRONICS', 50, 5),
        ('ELC002', 'Laptop HP Pavilion', 'ELECTRONICS', 25, 3),
        ('ELC003', 'Auriculares Sony', 'ELECTRONICS', 100, 10),
        ('ALI001', 'Aceite de Oliva 1L', 'ALIMENTACION', 200, 20),
        ('ALI002', 'Arroz Integral 5kg', 'ALIMENTACION', 80, 15),
        ('ALI003', 'Conservas de Tomate', 'ALIMENTACION', 300, 30),
        ('TEX001', 'Camisetas algodón', 'TEXTILES', 150, 20),
        ('TEX002', 'Jeans azules', 'TEXTILES', 80, 10),
        ('TEX003', 'Zapatos deportivos', 'TEXTILES', 45, 5),
        ('LIM001', 'Detergente multiusos', 'LIMPIEZA', 120, 15),
        ('LIM002', 'Esponjas abrasivas', 'LIMPIEZA', 200, 25),
        ('LIM003', 'Lejía 1L', 'LIMPIEZA', 90, 12),
        ('HIG001', 'Champú anticaspa', 'HIGIENE', 75, 10),
        ('HIG002', 'Pasta dental', 'HIGIENE', 180, 20),
        ('HIG003', 'Jabón antibacterial', 'HIGIENE', 220, 25)
    ]
    
    for numero, descripcion, categoria_nombre, stock, minimo in productos_prueba:
        # Obtener categoría
        categoria = conn.execute(
            'SELECT id FROM categorias WHERE nombre = ?', (categoria_nombre,)
        ).fetchone()
        
        # Obtener ubicación aleatoria
        ubicacion = conn.execute(
            'SELECT id FROM ubicaciones ORDER BY RANDOM() LIMIT 1'
        ).fetchone()
        
        conn.execute(
            '''INSERT INTO productos 
               (numero, descripcion, categoria_id, ubicacion_id, cantidad_actual, cantidad_minima, precio_unitario) 
               VALUES (?, ?, ?, ?, ?, ?, ?)''',
            (
                numero, descripcion, categoria['id'], ubicacion['id'], 
                stock, minimo, round(random.uniform(5, 500), 2)
            )
        )
    
    # Insertar algunos movimientos de prueba
    productos = conn.execute('SELECT id, numero FROM productos').fetchall()
    
    for _ in range(50):  # 50 movimientos aleatorios
        producto = random.choice(productos)
        tipo = random.choice(['ENTRADA', 'SALIDA', 'AJUSTE'])
        cantidad = random.randint(1, 20)
        
        # Para SALIDA, la cantidad no puede ser mayor al stock actual
        if tipo == 'SALIDA':
            producto_info = conn.execute(
                'SELECT cantidad_actual FROM productos WHERE id = ?', (producto['id'],)
            ).fetchone()
            cantidad = min(cantidad, producto_info['cantidad_actual'])
        
        fecha_movimiento = datetime.now() - timedelta(days=random.randint(1, 30))
        
        motivos = ['Inventario inicial', 'Reposición', 'Venta', 'Ajuste por conteo', 'Devolución']
        conn.execute(
            '''INSERT INTO movimientos 
               (producto_id, tipo_movimiento, cantidad, motivo, usuario, fecha_movimiento) 
               VALUES (?, ?, ?, ?, ?, ?)''',
            (producto['id'], tipo, cantidad, random.choice(motivos), 'Usuario Sistema', fecha_movimiento)
        )
        
        # Actualizar stock en productos
        if tipo == 'ENTRADA':
            conn.execute(
                'UPDATE productos SET cantidad_actual = cantidad_actual + ? WHERE id = ?',
                (cantidad, producto['id'])
            )
        elif tipo == 'SALIDA':
            conn.execute(
                'UPDATE productos SET cantidad_actual = cantidad_actual - ? WHERE id = ?',
                (cantidad, producto['id'])
            )
        elif tipo == 'AJUSTE':
            # Para ajustes, usar un porcentaje aleatorio del stock actual
            ajuste = random.randint(-5, 5)
            conn.execute(
                'UPDATE productos SET cantidad_actual = MAX(0, cantidad_actual + ?) WHERE id = ?',
                (ajuste, producto['id'])
            )
    
    # Configuración inicial
    config = [
        ('empresa_nombre', 'Mi Empresa S.L.', 'Nombre de la empresa'),
        ('empresa_nif', 'B12345678', 'Número de identificación fiscal'),
        ('almacen_nombre', 'Almacén Principal', 'Nombre del almacén'),
        ('version_app', '1.0.0', 'Versión de la aplicación'),
        ('moneda', 'EUR', 'Moneda utilizada'),
        ('impuesto_iva', '21', 'Porcentaje de IVA')
    ]
    
    for clave, valor, descripcion in config:
        conn.execute(
            'INSERT INTO configuracion (clave, valor, descripcion) VALUES (?, ?, ?)',
            (clave, valor, descripcion)
        )
    
    conn.commit()
    conn.close()
    
    print("✅ Base de datos creada exitosamente con datos de prueba!")
    print("📊 Datos insertados:")
    print("   - 5 categorías")
    print("   - 4 zonas con 4 estanterías cada una")
    print("   - 80 ubicaciones")
    print("   - 15 productos de ejemplo")
    print("   - 50 movimientos aleatorios")
    print("   - 6 configuraciones")

if __name__ == '__main__':
    crear_base_datos()