#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de demostración para el Sistema de Inventario
Crea productos de ejemplo para mostrar las funcionalidades
"""

import sqlite3
import random
from datetime import datetime, timedelta

def crear_productos_demo():
    """Crea productos de demostración"""
    
    # Conectar a la base de datos
    conn = sqlite3.connect('inventario.db')
    cursor = conn.cursor()
    
    print("🎭 Creando productos de demostración...")
    
    # Productos de ejemplo basados en los datos reales analizados
    productos_demo = [
        # Productos de Zona B1
        {
            'numero': '150881',
            'descripcion': 'MANETA FIG.15 Ø80 a 500',
            'categoria_id': 1,  # Válvulas
            'ubicacion_codigo': 'B1-1-01-0',
            'cantidad_actual': 15,
            'cantidad_minima': 5,
            'cantidad_maxima': 50,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 45.50
        },
        {
            'numero': '3905G-1',
            'descripcion': 'V. RETENC. AXIAL GRIS BRIDAS FIG.39 Ø50 PN16',
            'categoria_id': 1,  # Válvulas
            'ubicacion_codigo': 'B1-1-01-0',
            'cantidad_actual': 8,
            'cantidad_minima': 10,
            'cantidad_maxima': 30,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 125.75
        },
        {
            'numero': '3908G-1',
            'descripcion': 'V. RETENC. AXIAL GRIS BRIDAS FIG.39 Ø80 PN16',
            'categoria_id': 1,  # Válvulas
            'ubicacion_codigo': 'B1-1-01-0',
            'cantidad_actual': 12,
            'cantidad_minima': 5,
            'cantidad_maxima': 25,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 89.30
        },
        {
            'numero': '30195',
            'descripcion': 'TORNILLO DIN 931 M14X100',
            'categoria_id': 2,  # Tornillería
            'ubicacion_codigo': 'B1-1-16-2',
            'cantidad_actual': 45,
            'cantidad_minima': 20,
            'cantidad_maxima': 200,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 2.15
        },
        {
            'numero': '30196',
            'descripcion': 'TORNILLO DIN 931 M14X110',
            'categoria_id': 2,  # Tornillería
            'ubicacion_codigo': 'B1-1-16-2',
            'cantidad_actual': 3,
            'cantidad_minima': 20,
            'cantidad_maxima': 200,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 2.35
        },
        {
            'numero': '30197',
            'descripcion': 'TORNILLO DIN 931 M14X120',
            'categoria_id': 2,  # Tornillería
            'ubicacion_codigo': 'B1-1-15-2',
            'cantidad_actual': 1,
            'cantidad_minima': 15,
            'cantidad_maxima': 150,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 2.55
        },
        
        # Productos de Zona C1
        {
            'numero': '152503',
            'descripcion': 'BASE FIG.15 Ø250',
            'categoria_id': 1,  # Válvulas
            'ubicacion_codigo': 'C1-1-01-0',
            'cantidad_actual': 25,
            'cantidad_minima': 10,
            'cantidad_maxima': 50,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 156.80
        },
        {
            'numero': '144503',
            'descripcion': 'CLAPETA GRANDE FIG.14 Ø450',
            'categoria_id': 1,  # Válvulas
            'ubicacion_codigo': 'C1-1-01-1',
            'cantidad_actual': 7,
            'cantidad_minima': 8,
            'cantidad_maxima': 20,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 78.25
        },
        {
            'numero': '144504',
            'descripcion': 'REGLETA FIG.14 Ø450',
            'categoria_id': 1,  # Válvulas
            'ubicacion_codigo': 'C1-1-01-1',
            'cantidad_actual': 15,
            'cantidad_minima': 5,
            'cantidad_maxima': 30,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 32.40
        },
        
        # Productos de Zona C2
        {
            'numero': '10101',
            'descripcion': 'BASE FIG.1 Nº1',
            'categoria_id': 4,  # Accesorios
            'ubicacion_codigo': 'C2-5-01-0',
            'cantidad_actual': 0,
            'cantidad_minima': 10,
            'cantidad_maxima': 100,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 25.90
        },
        {
            'numero': '010101-00',
            'descripcion': 'BASE GG-25 FIG.1 Nº1',
            'categoria_id': 4,  # Accesorios
            'ubicacion_codigo': 'C2-5-01-0',
            'cantidad_actual': 18,
            'cantidad_minima': 5,
            'cantidad_maxima': 50,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 89.50
        },
        {
            'numero': '10105',
            'descripcion': 'PALANCA FIG.1 Nº1-2',
            'categoria_id': 4,  # Accesorios
            'ubicacion_codigo': 'C2-5-01-1',
            'cantidad_actual': 32,
            'cantidad_minima': 15,
            'cantidad_maxima': 80,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 12.75
        },
        {
            'numero': '10102',
            'descripcion': 'CILINDRO HIERRO FIG.1 Nº1',
            'categoria_id': 4,  # Accesorios
            'ubicacion_codigo': 'C2-6-01-2',
            'cantidad_actual': 25,
            'cantidad_minima': 10,
            'cantidad_maxima': 60,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 67.30
        },
        {
            'numero': '010102-00',
            'descripcion': 'CILINDRO HIERRO GG-25 FIG.1 Nº1',
            'categoria_id': 4,  # Accesorios
            'ubicacion_codigo': 'C2-6-01-2',
            'cantidad_actual': 0,
            'cantidad_minima': 5,
            'cantidad_maxima': 30,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 145.80
        },
        
        # Productos con stock bajo para alertas
        {
            'numero': '53944',
            'descripcion': 'AC. ELECTRICO MONOFASICO J3 L85',
            'categoria_id': 6,  # Eléctrico
            'ubicacion_codigo': 'B2-2-01-0',
            'cantidad_actual': 2,
            'cantidad_minima': 5,
            'cantidad_maxima': 25,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 234.50
        },
        {
            'numero': '53962',
            'descripcion': 'AC. ELECTRICO MONOFASICO J4C S35',
            'categoria_id': 6,  # Eléctrico
            'ubicacion_codigo': 'B2-2-01-1',
            'cantidad_actual': 1,
            'cantidad_minima': 8,
            'cantidad_maxima': 40,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 198.75
        },
        
        # Productos sin ubicación (para mostrar funcionalidad)
        {
            'numero': '32375',
            'descripcion': 'TUERCA DIN 934 M27 ZINCADA',
            'categoria_id': 2,  # Tornillería
            'ubicacion_codigo': None,
            'cantidad_actual': 150,
            'cantidad_minima': 50,
            'cantidad_maxima': 500,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 1.85
        },
        {
            'numero': '32378',
            'descripcion': 'TUERCA DIN 934 M30 ZINCADA',
            'categoria_id': 2,  # Tornillería
            'ubicacion_codigo': None,
            'cantidad_actual': 89,
            'cantidad_minima': 30,
            'cantidad_maxima': 300,
            'unidad_medida': 'UNIDAD',
            'precio_unitario': 2.10
        }
    ]
    
    productos_creados = 0
    
    for producto in productos_demo:
        try:
            # Obtener ubicación ID si existe
            ubicacion_id = None
            if producto['ubicacion_codigo']:
                cursor.execute('SELECT id FROM ubicaciones WHERE codigo_completo = ?', 
                             (producto['ubicacion_codigo'],))
                ubicacion_row = cursor.fetchone()
                if ubicacion_row:
                    ubicacion_id = ubicacion_row[0]
                else:
                    print(f"   ⚠️ Ubicación no encontrada: {producto['ubicacion_codigo']}")
                    continue
            
            # Verificar si ya existe
            cursor.execute('SELECT id FROM productos WHERE numero = ?', (producto['numero'],))
            if cursor.fetchone():
                print(f"   ⚠️ Producto ya existe: {producto['numero']}")
                continue
            
            # Crear producto
            cursor.execute('''
            INSERT INTO productos 
            (numero, descripcion, categoria_id, ubicacion_id, cantidad_actual, 
             cantidad_minima, cantidad_maxima, unidad_medida, precio_unitario, 
             fecha_creacion, fecha_actualizacion, activo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                producto['numero'], producto['descripcion'], producto['categoria_id'],
                ubicacion_id, producto['cantidad_actual'], producto['cantidad_minima'],
                producto['cantidad_maxima'], producto['unidad_medida'], producto['precio_unitario'],
                datetime.now(), datetime.now(), 1
            ))
            
            productos_creados += 1
            print(f"   ✅ {producto['numero']} - {producto['descripcion'][:50]}...")
            
        except Exception as e:
            print(f"   ❌ Error creando {producto['numero']}: {e}")
    
    # Crear movimientos de ejemplo
    crear_movimientos_demo(cursor, conn)
    
    conn.commit()
    conn.close()
    
    print(f"\n🎉 ¡Productos de demostración creados!")
    print(f"📦 Total productos: {productos_creados}")
    
    return productos_creados

def crear_movimientos_demo(cursor, conn):
    """Crea movimientos de ejemplo"""
    
    print("📋 Creando movimientos de demostración...")
    
    # Obtener algunos productos para crear movimientos
    cursor.execute('''
    SELECT id, numero, cantidad_actual FROM productos 
    WHERE activo = 1 LIMIT 10
    ''')
    productos = cursor.fetchall()
    
    tipos_movimiento = ['ENTRADA', 'SALIDA', 'AJUSTE']
    motivos = [
        'Inventario inicial',
        'Compra a proveedor',
        'Venta a cliente',
        'Control de stock',
        'Devolución',
        'Transferencia interna',
        'Inspección de calidad'
    ]
    
    movimientos_creados = 0
    
    for i, (producto_id, numero, cantidad_actual) in enumerate(productos[:5]):
        # Crear 2-3 movimientos por producto
        for j in range(random.randint(2, 4)):
            tipo = random.choice(tipos_movimiento)
            cantidad = random.randint(1, min(10, cantidad_actual + 20))
            motivo = random.choice(motivos)
            fecha_movimiento = datetime.now() - timedelta(days=random.randint(1, 30))
            
            # Calcular cantidades
            if tipo == 'ENTRADA':
                cantidad_anterior = max(0, cantidad_actual - cantidad)
                cantidad_nueva = cantidad_actual
            elif tipo == 'SALIDA':
                cantidad_anterior = cantidad_actual
                cantidad_nueva = max(0, cantidad_actual - cantidad)
            else:  # AJUSTE
                cantidad_anterior = cantidad_actual
                cantidad_nueva = cantidad
                cantidad = abs(cantidad_nueva - cantidad_anterior)
            
            try:
                cursor.execute('''
                INSERT INTO movimientos 
                (producto_id, tipo_movimiento, cantidad, cantidad_anterior, 
                 cantidad_nueva, motivo, usuario, fecha_movimiento)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (producto_id, tipo, cantidad, cantidad_anterior, cantidad_nueva,
                      motivo, 'usuario_demo', fecha_movimiento))
                
                movimientos_creados += 1
                
            except Exception as e:
                print(f"   ❌ Error creando movimiento para {numero}: {e}")
    
    print(f"   ✅ {movimientos_creados} movimientos creados")

def generar_estadisticas_demo():
    """Muestra estadísticas de los datos de demostración"""
    
    conn = sqlite3.connect('inventario.db')
    cursor = conn.cursor()
    
    print("\n📊 ESTADÍSTICAS DE LA DEMOSTRACIÓN")
    print("=" * 40)
    
    # Total productos
    total = cursor.execute('SELECT COUNT(*) FROM productos WHERE activo = 1').fetchone()[0]
    print(f"📦 Total productos: {total}")
    
    # Productos por categoría
    print("\n📂 Por categoría:")
    cursor.execute('''
    SELECT c.nombre, COUNT(p.id) as cantidad 
    FROM categorias c 
    LEFT JOIN productos p ON c.id = p.categoria_id AND p.activo = 1 
    GROUP BY c.id, c.nombre 
    ORDER BY cantidad DESC
    ''')
    
    for nombre, cantidad in cursor.fetchall():
        print(f"   {nombre}: {cantidad}")
    
    # Productos con stock bajo
    stock_bajo = cursor.execute('''
    SELECT COUNT(*) FROM productos 
    WHERE activo = 1 AND cantidad_actual <= cantidad_minima
    ''').fetchone()[0]
    print(f"\n⚠️ Productos con stock bajo: {stock_bajo}")
    
    # Productos sin ubicación
    sin_ubicacion = cursor.execute('''
    SELECT COUNT(*) FROM productos 
    WHERE activo = 1 AND ubicacion_id IS NULL
    ''').fetchone()[0]
    print(f"📍 Productos sin ubicación: {sin_ubicacion}")
    
    # Valor total del inventario
    cursor.execute('''
    SELECT SUM(cantidad_actual * precio_unitario) as valor_total
    FROM productos 
    WHERE activo = 1 AND precio_unitario > 0
    ''')
    valor_total = cursor.fetchone()[0] or 0
    print(f"💰 Valor total inventario: €{valor_total:,.2f}")
    
    conn.close()

def main():
    """Función principal"""
    print("🎭 SCRIPT DE DEMOSTRACIÓN DEL SISTEMA DE INVENTARIO")
    print("=" * 55)
    
    if not sqlite3.connect('inventario.db').execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall():
        print("❌ Error: No se encontró la base de datos. Ejecuta primero crear_base_datos_inventario.py")
        return
    
    productos_creados = crear_productos_demo()
    generar_estadisticas_demo()
    
    print("\n🎯 DATOS DE DEMOSTRACIÓN LISTOS")
    print("=" * 30)
    print(f"✅ {productos_creados} productos creados")
    print("✅ Movimientos de ejemplo generados")
    print("✅ Datos listos para explorar")
    
    print("\n🚀 PRÓXIMO PASO:")
    print("   Ejecuta: python app.py")
    print("   Y explora: http://localhost:5000")
    print("\n💡 USA LAS CREDENCIALES:")
    print("   Usuario: admin | Contraseña: admin123")

if __name__ == "__main__":
    main()