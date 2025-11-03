#!/usr/bin/env python3
"""
Aplicación Móvil del Sistema de Inventario
Progressive Web App (PWA) optimizada para móviles
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
import sqlite3
import os
from datetime import datetime, timedelta
import json

app = Flask(__name__)
app.secret_key = 'clave_secreta_inventario_mobile'

# Configuración de la base de datos
DATABASE = 'inventario.db'

def get_db_connection():
    """Conectar a la base de datos"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """Inicializar base de datos si no existe"""
    if not os.path.exists(DATABASE):
        return False
    return True

def login_required(f):
    """Decorador para requerir login"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'usuario_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Rutas de autenticación
@app.route('/mobile/login', methods=['GET', 'POST'])
def login():
    """Pantalla de login para móvil"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Credenciales simples para demo
        if username == 'admin' and password == 'admin':
            session['usuario_id'] = 1
            session['username'] = username
            flash('¡Bienvenido!', 'success')
            return redirect(url_for('mobile_dashboard'))
        else:
            flash('Credenciales incorrectas', 'error')
    
    return render_template('mobile/login.html')

@app.route('/mobile/logout')
def logout():
    """Cerrar sesión"""
    session.clear()
    flash('Sesión cerrada', 'info')
    return redirect(url_for('login'))

# Dashboard móvil
@app.route('/mobile')
@login_required
def mobile_dashboard():
    """Dashboard principal móvil"""
    if not init_database():
        return jsonify({'error': 'Base de datos no inicializada'})
    
    conn = get_db_connection()
    
    # Estadísticas rápidas
    total_productos = conn.execute('SELECT COUNT(*) as count FROM productos WHERE activo = 1').fetchone()['count']
    productos_bajo_stock = conn.execute('SELECT COUNT(*) as count FROM productos WHERE activo = 1 AND cantidad_actual <= cantidad_minima').fetchone()['count']
    movimientos_hoy = conn.execute('SELECT COUNT(*) as count FROM movimientos WHERE DATE(fecha_movimiento) = DATE("now")').fetchone()['count']
    
    # Productos con stock bajo
    productos_bajo = conn.execute('''
        SELECT p.id, p.numero, p.descripcion, p.cantidad_actual, p.cantidad_minima
        FROM productos p 
        WHERE p.activo = 1 AND p.cantidad_actual <= p.cantidad_minima
        ORDER BY (p.cantidad_actual * 1.0 / p.cantidad_minima) ASC
        LIMIT 5
    ''').fetchall()
    
    # Movimientos recientes
    movimientos_recientes = conn.execute('''
        SELECT m.fecha_movimiento, m.tipo_movimiento, m.cantidad, p.numero, p.descripcion
        FROM movimientos m
        JOIN productos p ON m.producto_id = p.id
        ORDER BY m.fecha_movimiento DESC
        LIMIT 10
    ''').fetchall()
    
    conn.close()
    
    return render_template('mobile/dashboard.html',
                         total_productos=total_productos,
                         productos_bajo_stock=productos_bajo_stock,
                         movimientos_hoy=movimientos_hoy,
                         productos_bajo=productos_bajo,
                         movimientos_recientes=movimientos_recientes)

# Gestión de productos móvil
@app.route('/mobile/productos')
@login_required
def mobile_productos():
    """Lista de productos para móvil"""
    if not init_database():
        return jsonify({'error': 'Base de datos no inicializada'})
    
    conn = get_db_connection()
    
    # Filtros de búsqueda
    search = request.args.get('search', '')
    categoria = request.args.get('categoria', '')
    
    query = '''
        SELECT p.id, p.numero, p.descripcion, p.cantidad_actual, p.cantidad_minima,
               c.nombre as categoria_nombre, c.color_codigo
        FROM productos p
        LEFT JOIN categorias c ON p.categoria_id = c.id
        WHERE p.activo = 1
    '''
    params = []
    
    if search:
        query += ' AND (p.numero LIKE ? OR p.descripcion LIKE ?)'
        params.extend([f'%{search}%', f'%{search}%'])
    
    if categoria:
        query += ' AND c.nombre = ?'
        params.append(categoria)
    
    query += ' ORDER BY p.numero'
    
    productos = conn.execute(query, params).fetchall()
    categorias = conn.execute('SELECT * FROM categorias WHERE activa = 1 ORDER BY nombre').fetchall()
    
    conn.close()
    
    return render_template('mobile/productos.html',
                         productos=productos,
                         categorias=categorias,
                         search=search,
                         categoria_selected=categoria)

@app.route('/mobile/producto/<int:producto_id>')
@login_required
def mobile_detalle_producto(producto_id):
    """Detalle de producto para móvil"""
    conn = get_db_connection()
    
    producto = conn.execute('''
        SELECT p.*, c.nombre as categoria_nombre, c.color_codigo
        FROM productos p
        LEFT JOIN categorias c ON p.categoria_id = c.id
        WHERE p.id = ? AND p.activo = 1
    ''', (producto_id,)).fetchone()
    
    if not producto:
        conn.close()
        flash('Producto no encontrado', 'error')
        return redirect(url_for('mobile_productos'))
    
    # Movimientos del producto
    movimientos = conn.execute('''
        SELECT m.*, u.nombre as usuario_nombre
        FROM movimientos m
        LEFT JOIN usuarios u ON m.usuario_id = u.id
        WHERE m.producto_id = ?
        ORDER BY m.fecha_movimiento DESC
        LIMIT 20
    ''', (producto_id,)).fetchall()
    
    conn.close()
    
    return render_template('mobile/detalle_producto.html',
                         producto=producto,
                         movimientos=movimientos)

# Gestión de movimientos móvil
@app.route('/mobile/movimiento', methods=['GET', 'POST'])
@login_required
def mobile_nuevo_movimiento():
    """Nuevo movimiento para móvil"""
    if not init_database():
        return jsonify({'error': 'Base de datos no inicializada'})
    
    conn = get_db_connection()
    
    if request.method == 'POST':
        producto_id = request.form.get('producto_id')
        tipo_movimiento = request.form.get('tipo_movimiento')
        cantidad = int(request.form.get('cantidad', 0))
        motivo = request.form.get('motivo', '')
        documento = request.form.get('documento', '')
        
        try:
            # Verificar producto
            producto = conn.execute('SELECT * FROM productos WHERE id = ? AND activo = 1', (producto_id,)).fetchone()
            if not producto:
                flash('Producto no encontrado', 'error')
                return redirect(url_for('mobile_nuevo_movimiento'))
            
            # Validar cantidad según tipo de movimiento
            if tipo_movimiento == 'SALIDA' and producto['cantidad_actual'] < cantidad:
                flash('No hay suficiente stock', 'error')
                return redirect(url_for('mobile_nuevo_movimiento'))
            
            # Insertar movimiento
            conn.execute('''
                INSERT INTO movimientos (producto_id, tipo_movimiento, cantidad, motivo, usuario_id, documento_referencia)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (producto_id, tipo_movimiento, cantidad, motivo, session['usuario_id'], documento))
            
            # Actualizar stock
            if tipo_movimiento == 'ENTRADA':
                conn.execute('UPDATE productos SET cantidad_actual = cantidad_actual + ? WHERE id = ?', (cantidad, producto_id))
            elif tipo_movimiento == 'SALIDA':
                conn.execute('UPDATE productos SET cantidad_actual = cantidad_actual - ? WHERE id = ?', (cantidad, producto_id))
            elif tipo_movimiento == 'AJUSTE':
                conn.execute('UPDATE productos SET cantidad_actual = ? WHERE id = ?', (cantidad, producto_id))
            
            conn.commit()
            flash('Movimiento registrado exitosamente', 'success')
            return redirect(url_for('mobile_dashboard'))
            
        except Exception as e:
            conn.rollback()
            flash(f'Error al registrar movimiento: {str(e)}', 'error')
    
    # Obtener productos para el formulario
    productos = conn.execute('''
        SELECT p.id, p.numero, p.descripcion, p.cantidad_actual
        FROM productos p 
        WHERE p.activo = 1 
        ORDER BY p.numero
    ''').fetchall()
    
    conn.close()
    
    return render_template('mobile/movimiento.html', productos=productos)

@app.route('/mobile/movimientos')
@login_required
def mobile_movimientos():
    """Lista de movimientos para móvil"""
    conn = get_db_connection()
    
    # Filtros
    tipo = request.args.get('tipo', '')
    fecha_desde = request.args.get('fecha_desde', '')
    fecha_hasta = request.args.get('fecha_hasta', '')
    
    query = '''
        SELECT m.*, p.numero as producto_numero, p.descripcion as producto_descripcion
        FROM movimientos m
        JOIN productos p ON m.producto_id = p.id
        WHERE 1=1
    '''
    params = []
    
    if tipo:
        query += ' AND m.tipo_movimiento = ?'
        params.append(tipo)
    
    if fecha_desde:
        query += ' AND DATE(m.fecha_movimiento) >= ?'
        params.append(fecha_desde)
    
    if fecha_hasta:
        query += ' AND DATE(m.fecha_movimiento) <= ?'
        params.append(fecha_hasta)
    
    query += ' ORDER BY m.fecha_movimiento DESC LIMIT 50'
    
    movimientos = conn.execute(query, params).fetchall()
    conn.close()
    
    return render_template('mobile/movimientos.html',
                         movimientos=movimientos,
                         tipo=tipo,
                         fecha_desde=fecha_desde,
                         fecha_hasta=fecha_hasta)

# API endpoints para app móvil
@app.route('/mobile/api/productos')
@login_required
def api_productos():
    """API para obtener productos"""
    conn = get_db_connection()
    productos = conn.execute('SELECT * FROM productos WHERE activo = 1').fetchall()
    conn.close()
    
    return jsonify([dict(row) for row in productos])

@app.route('/mobile/api/producto/<int:producto_id>')
@login_required
def api_producto_detalle(producto_id):
    """API para obtener detalle de producto"""
    conn = get_db_connection()
    producto = conn.execute('SELECT * FROM productos WHERE id = ?', (producto_id,)).fetchone()
    conn.close()
    
    if producto:
        return jsonify(dict(producto))
    else:
        return jsonify({'error': 'Producto no encontrado'}), 404

@app.route('/mobile/api/estadisticas')
@login_required
def api_estadisticas():
    """API para obtener estadísticas rápidas"""
    conn = get_db_connection()
    
    stats = {
        'total_productos': conn.execute('SELECT COUNT(*) as count FROM productos WHERE activo = 1').fetchone()['count'],
        'productos_bajo_stock': conn.execute('SELECT COUNT(*) as count FROM productos WHERE activo = 1 AND cantidad_actual <= cantidad_minima').fetchone()['count'],
        'movimientos_hoy': conn.execute('SELECT COUNT(*) as count FROM movimientos WHERE DATE(fecha_movimiento) = DATE("now")').fetchone()['count']
    }
    
    conn.close()
    return jsonify(stats)

# PWA: Service Worker y manifest
@app.route('/mobile/manifest.json')
def manifest():
    """Manifest para PWA"""
    return jsonify({
        "name": "Inventario Mobile",
        "short_name": "Inventario",
        "description": "Sistema de Gestión de Inventario Móvil",
        "start_url": "/mobile",
        "display": "standalone",
        "background_color": "#ffffff",
        "theme_color": "#007bff",
        "icons": [
            {
                "src": "/static/mobile/icon-192.png",
                "sizes": "192x192",
                "type": "image/png"
            },
            {
                "src": "/static/mobile/icon-512.png",
                "sizes": "512x512",
                "type": "image/png"
            }
        ]
    })

@app.route('/mobile/service-worker.js')
def service_worker():
    """Service Worker para PWA"""
    sw_content = """
    const CACHE_NAME = 'inventario-mobile-v1';
    const urlsToCache = [
        '/mobile',
        '/static/mobile/style.css',
        '/static/mobile/app.js'
    ];

    self.addEventListener('install', function(event) {
        event.waitUntil(
            caches.open(CACHE_NAME)
                .then(function(cache) {
                    return cache.addAll(urlsToCache);
                })
        );
    });

    self.addEventListener('fetch', function(event) {
        event.respondWith(
            caches.match(event.request)
                .then(function(response) {
                    return response || fetch(event.request);
                }
            )
        );
    });
    """
    return sw_content, {'Content-Type': 'application/javascript'}

if __name__ == '__main__':
    print("📱 Iniciando Aplicación Móvil de Inventario...")
    print("🌐 URL: http://localhost:5001/mobile")
    print("👤 Usuario: admin | Contraseña: admin")
    app.run(debug=True, host='0.0.0.0', port=5001)