#!/usr/bin/env python3
"""
Sistema de Control de Inventario - Aplicación Flask Limpia
Versión simplificada para evitar conflictos con imports
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'inventario_secreto_2024_clean'

def get_db_connection():
    """Obtener conexión a la base de datos"""
    conn = sqlite3.connect('inventario.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """Inicializar la base de datos si no existe"""
    if not os.path.exists('inventario.db'):
        print("⚠️ Base de datos no encontrada.")
        return False
    return True

# === RUTAS PRINCIPALES ===

@app.route('/')
def dashboard():
    """Dashboard principal"""
    if not init_database():
        return '''
        <h1>🚀 Sistema de Control de Inventario</h1>
        <div class="alert alert-warning">
            <strong>Base de datos no encontrada.</strong><br>
            Ejecuta primero: <code>python crear_base_datos_simple.py</code>
        </div>
        <a href="#" onclick="window.location.reload()" class="btn btn-primary">Verificar nuevamente</a>
        '''
    
    conn = get_db_connection()
    
    # Estadísticas generales
    stats = {}
    
    # Total de productos
    stats['total_productos'] = conn.execute('SELECT COUNT(*) FROM productos WHERE activo = 1').fetchone()[0]
    
    # Productos con stock bajo
    stats['stock_bajo'] = conn.execute('''
    SELECT COUNT(*) FROM productos 
    WHERE activo = 1 AND cantidad_actual <= cantidad_minima
    ''').fetchone()[0]
    
    # Movimientos recientes
    stats['movimientos_hoy'] = conn.execute('''
    SELECT COUNT(*) FROM movimientos 
    WHERE DATE(fecha_movimiento) = DATE('now')
    ''').fetchone()[0]
    
    # Productos recientes (últimas 24 horas)
    stats['productos_recientes'] = conn.execute('''
    SELECT p.numero, p.descripcion, p.cantidad_actual
    FROM productos p 
    WHERE p.activo = 1 
    ORDER BY p.fecha_actualizacion DESC 
    LIMIT 10
    ''').fetchall()
    
    conn.close()
    
    return render_template('dashboard.html', stats=stats)

@app.route('/productos')
def listar_productos():
    """Listar productos con filtros"""
    if not init_database():
        return redirect(url_for('dashboard'))
    
    conn = get_db_connection()
    
    # Parámetros de búsqueda y filtros
    busqueda = request.args.get('busqueda', '').strip()
    
    # Construir consulta
    query = '''
    SELECT p.*, c.nombre as categoria_nombre
    FROM productos p
    LEFT JOIN categorias c ON p.categoria_id = c.id
    WHERE p.activo = 1
    '''
    params = []
    
    if busqueda:
        query += ' AND (p.numero LIKE ? OR p.descripcion LIKE ?)'
        params.extend([f'%{busqueda}%', f'%{busqueda}%'])
    
    query += ' ORDER BY p.numero'
    
    productos = conn.execute(query, params).fetchall()
    conn.close()
    
    return render_template('productos.html', productos=productos)

@app.route('/producto/<int:producto_id>')
def detalle_producto(producto_id):
    """Ver detalle de un producto"""
    if not init_database():
        return redirect(url_for('dashboard'))
    
    conn = get_db_connection()
    
    # Información del producto
    producto = conn.execute('''
    SELECT p.*, c.nombre as categoria_nombre, c.color_codigo
    FROM productos p
    LEFT JOIN categorias c ON p.categoria_id = c.id
    WHERE p.id = ? AND p.activo = 1
    ''', (producto_id,)).fetchone()
    
    if not producto:
        flash('Producto no encontrado', 'error')
        return redirect(url_for('listar_productos'))
    
    # Historial de movimientos
    movimientos = conn.execute('''
    SELECT *
    FROM movimientos 
    WHERE producto_id = ?
    ORDER BY fecha_movimiento DESC
    LIMIT 20
    ''', (producto_id,)).fetchall()
    
    # Fotos del producto
    fotos = conn.execute('''
    SELECT * FROM fotos_productos 
    WHERE producto_id = ?
    ORDER BY es_principal DESC, fecha_subida DESC
    ''', (producto_id,)).fetchall()
    
    conn.close()
    
    return render_template('detalle_producto.html', producto=producto, 
                         movimientos=movimientos, fotos=fotos)

@app.route('/nuevo_producto')
def nuevo_producto():
    """Crear nuevo producto"""
    return '''
    <h1>➕ Nuevo Producto</h1>
    <p>Funcionalidad en desarrollo...</p>
    <a href="/" class="btn btn-primary">Volver al Inicio</a>
    '''

@app.route('/movimiento')
def nuevo_movimiento():
    """Registrar nuevo movimiento"""
    if not init_database():
        return redirect(url_for('dashboard'))
    
    conn = get_db_connection()
    
    # Obtener productos activos
    productos = conn.execute('''
    SELECT p.id, p.numero, p.descripcion, p.cantidad_actual
    FROM productos p 
    WHERE p.activo = 1
    ORDER BY p.numero
    ''').fetchall()
    
    conn.close()
    
    return render_template('movimiento.html', productos=productos)

@app.route('/estadisticas')
def estadisticas():
    """Página de estadísticas"""
    if not init_database():
        return redirect(url_for('dashboard'))
    
    conn = get_db_connection()
    
    # Estadísticas por categoría
    categorias_stats = conn.execute('''
    SELECT c.nombre, c.color_codigo, COUNT(p.id) as cantidad_productos,
           SUM(p.cantidad_actual) as stock_total
    FROM categorias c 
    LEFT JOIN productos p ON c.id = p.categoria_id AND p.activo = 1 
    WHERE c.activa = 1
    GROUP BY c.id, c.nombre, c.color_codigo 
    ORDER BY cantidad_productos DESC
    ''').fetchall()
    
    # Estadísticas por zona
    zonas_stats = conn.execute('''
    SELECT z.codigo, z.nombre, COUNT(p.id) as cantidad_productos,
           SUM(p.cantidad_actual) as stock_total
    FROM zonas z 
    LEFT JOIN estanterias e ON z.id = e.zona_id 
    LEFT JOIN ubicaciones u ON e.id = u.estanteria_id 
    LEFT JOIN productos p ON u.id = p.ubicacion_id AND p.activo = 1 
    WHERE z.activa = 1
    GROUP BY z.id, z.codigo, z.nombre 
    ORDER BY cantidad_productos DESC
    ''').fetchall()
    
    # Movimientos por día (últimos 30 días)
    movimientos_diarios = conn.execute('''
    SELECT DATE(fecha_movimiento) as fecha, COUNT(*) as cantidad,
           tipo_movimiento
    FROM movimientos 
    WHERE fecha_movimiento >= DATE('now', '-30 days')
    GROUP BY DATE(fecha_movimiento), tipo_movimiento
    ORDER BY fecha DESC
    ''').fetchall()
    
    # Productos con stock bajo
    stock_bajo = conn.execute('''
    SELECT p.id, p.numero, p.descripcion, p.cantidad_actual, p.cantidad_minima
    FROM productos p
    WHERE p.activo = 1 AND p.cantidad_actual <= p.cantidad_minima
    ORDER BY (p.cantidad_actual * 1.0 / p.cantidad_minima) ASC
    LIMIT 20
    ''').fetchall()
    
    conn.close()
    
    return render_template('estadisticas.html', 
                         categorias_stats=categorias_stats,
                         zonas_stats=zonas_stats,
                         movimientos_diarios=movimientos_diarios,
                         stock_bajo=stock_bajo)

@app.route('/mapa_almacen')
def mapa_almacen():
    """Mapa visual del almacén"""
    return '''
    <h1>🗺️ Mapa del Almacén</h1>
    <p>Funcionalidad en desarrollo...</p>
    <a href="/" class="btn btn-primary">Volver al Inicio</a>
    '''

# === MANEJO DE ERRORES ===

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

# === API DE BÚSQUEDA ===

@app.route('/buscar')
def buscar_productos():
    """API para búsqueda de productos"""
    busqueda = request.args.get('q', '').strip()
    
    if not busqueda:
        return jsonify([])
    
    if not init_database():
        return jsonify([])
    
    conn = get_db_connection()
    
    productos = conn.execute('''
    SELECT p.id, p.numero, p.descripcion, p.cantidad_actual
    FROM productos p
    WHERE p.activo = 1 AND (p.numero LIKE ? OR p.descripcion LIKE ?)
    ORDER BY p.numero
    LIMIT 20
    ''', (f'%{busqueda}%', f'%{busqueda}%')).fetchall()
    
    conn.close()
    
    resultados = []
    for producto in productos:
        resultados.append({
            'id': producto['id'],
            'numero': producto['numero'],
            'descripcion': producto['descripcion'],
            'cantidad': producto['cantidad_actual']
        })
    
    return jsonify(resultados)

# === CONFIGURACIÓN DE LA APLICACIÓN ===

if __name__ == '__main__':
    print("🚀 Iniciando Sistema de Control de Inventario (Versión Limpia)")
    print("📱 Accesible desde cualquier dispositivo")
    print("🌐 URL: http://localhost:5000")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)