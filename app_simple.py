#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Inventario v2.0 - Versión Simplificada Funcional
Aplicación web moderna con Flask y funcionalidades básicas implementadas
"""

import os
import sqlite3
import json
from datetime import datetime
from functools import wraps

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session, send_file
from werkzeug.security import generate_password_hash, check_password_hash

# Configuración de Flask
app = Flask(__name__)
app.secret_key = 'inventario_secreto_desarrollo_2024_secure'

# ================================
# UTILIDADES DE BASE DE DATOS
# ================================

def get_db_connection():
    """Obtener conexión a la base de datos"""
    conn = sqlite3.connect('inventario_v2.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """Inicializar base de datos si no existe"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Verificar si las tablas existen
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='usuarios'")
    if not cursor.fetchone():
        # Crear tablas (el script de inicio ya las creó)
        conn.commit()
    
    conn.close()

# ================================
# DECORADORES
# ================================

def login_required(f):
    """Decorador para requerir login"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Debes iniciar sesión para acceder a esta página', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorador para requerir rol de admin"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM usuarios WHERE id = ?', (session['user_id'],)).fetchone()
        conn.close()
        
        if not user or user['rol'] != 'admin':
            flash('No tienes permisos para acceder a esta página', 'error')
            return redirect(url_for('dashboard'))
        
        return f(*args, **kwargs)
    return decorated_function

# ================================
# RUTAS DE AUTENTICACIÓN
# ================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Página de login moderna"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM usuarios WHERE username = ? AND activo = 1', (username,)).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['rol'] = user['rol']
            session['nombre'] = user['nombre']
            
            # Actualizar último acceso
            conn = get_db_connection()
            conn.execute('UPDATE usuarios SET ultimo_acceso = ? WHERE id = ?', (datetime.now(), user['id']))
            conn.commit()
            conn.close()
            
            flash(f'¡Bienvenido {user["nombre"]}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Usuario o contraseña incorrectos', 'error')
    
    return render_template('login_simple.html')

@app.route('/logout')
def logout():
    """Cerrar sesión"""
    session.clear()
    flash('Sesión cerrada correctamente', 'info')
    return redirect(url_for('login'))

# ================================
# DASHBOARD PRINCIPAL
# ================================

@app.route('/')
def dashboard():
    """Dashboard con métricas modernas"""
    conn = get_db_connection()
    
    # Estadísticas básicas
    total_productos = conn.execute('SELECT COUNT(*) as count FROM productos WHERE activo = 1').fetchone()['count']
    productos_bajo_stock = conn.execute('SELECT COUNT(*) as count FROM productos WHERE activo = 1 AND cantidad_actual <= cantidad_minima').fetchone()['count']
    movimientos_hoy = conn.execute('SELECT COUNT(*) as count FROM movimientos WHERE DATE(fecha_movimiento) = DATE("now")').fetchone()['count']
    
    # Productos recientes
    productos_recientes = conn.execute('''
        SELECT * FROM productos 
        WHERE activo = 1 
        ORDER BY fecha_creacion DESC 
        LIMIT 5
    ''').fetchall()
    
    # Estadísticas por categoría
    categorias_stats = conn.execute('''
        SELECT c.nombre, c.color_codigo, COUNT(p.id) as cantidad_productos,
               COALESCE(SUM(p.cantidad_actual), 0) as stock_total
        FROM categorias c 
        LEFT JOIN productos p ON c.id = p.categoria_id AND p.activo = 1 
        WHERE c.activa = 1
        GROUP BY c.id, c.nombre, c.color_codigo 
        ORDER BY cantidad_productos DESC
    ''').fetchall()
    
    conn.close()
    
    return render_template('dashboard.html', 
                         total_productos=total_productos,
                         productos_bajo_stock=productos_bajo_stock,
                         movimientos_hoy=movimientos_hoy,
                         productos_recientes=productos_recientes,
                         categorias_stats=categorias_stats,
                         zonas_stats=[],  # Simplificado por ahora
                         alertas_stock=[],  # Simplificado por ahora
                         movimientos_recientes=[],  # Simplificado por ahora
                         stats={
                             'total_productos': total_productos,
                             'productos_bajo_stock': productos_bajo_stock,
                             'productos_sin_stock': 0,
                             'movimientos_hoy': movimientos_hoy,
                             'valor_total_inventario': 0,
                             'usuarios_activos': 1
                         })

# ================================
# GESTIÓN DE PRODUCTOS
# ================================

@app.route('/productos')
@login_required
def listar_productos():
    """Listar productos con búsqueda"""
    conn = get_db_connection()
    
    # Parámetros de búsqueda
    busqueda = request.args.get('busqueda', '').strip()
    
    # Construir consulta
    query = '''
        SELECT p.*, c.nombre as categoria_nombre, c.color_codigo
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
    categorias = conn.execute('SELECT * FROM categorias WHERE activa = 1 ORDER BY nombre').fetchall()
    
    conn.close()
    
    return render_template('productos_simple.html', 
                         productos=productos, 
                         categorias=categorias,
                         busqueda=busqueda,
                         current_user=session.get('username', 'admin'))

@app.route('/producto/<int:producto_id>')
@login_required
def detalle_producto(producto_id):
    """Ver detalle de producto"""
    conn = get_db_connection()
    
    producto = conn.execute('''
        SELECT p.*, c.nombre as categoria_nombre, c.color_codigo
        FROM productos p
        LEFT JOIN categorias c ON p.id = p.categoria_id
        WHERE p.id = ? AND p.activo = 1
    ''', (producto_id,)).fetchone()
    
    conn.close()
    
    if not producto:
        flash('Producto no encontrado', 'error')
        return redirect(url_for('listar_productos'))
    
    return render_template('detalle_producto_simple.html', 
                         producto=producto,
                         current_user=session.get('username', 'admin'))

# ================================
# API ENDPOINTS
# ================================

@app.route('/api/productos')
@login_required
def api_productos():
    """API para obtener productos"""
    conn = get_db_connection()
    productos = conn.execute('SELECT * FROM productos WHERE activo = 1').fetchall()
    conn.close()
    
    return jsonify([dict(row) for row in productos])

@app.route('/api/estadisticas')
@login_required
def api_estadisticas():
    """API para obtener estadísticas"""
    conn = get_db_connection()
    
    stats = {
        'total_productos': conn.execute('SELECT COUNT(*) as count FROM productos WHERE activo = 1').fetchone()['count'],
        'productos_bajo_stock': conn.execute('SELECT COUNT(*) as count FROM productos WHERE activo = 1 AND cantidad_actual <= cantidad_minima').fetchone()['count'],
        'movimientos_hoy': conn.execute('SELECT COUNT(*) as count FROM movimientos WHERE DATE(fecha_movimiento) = DATE("now")').fetchone()['count']
    }
    
    conn.close()
    return jsonify(stats)

# ================================
# MANEJO DE ERRORES
# ================================

@app.errorhandler(404)
def not_found_error(error):
    return render_template('errors/404.html', current_user=session.get('username', 'admin')), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('errors/500.html', current_user=session.get('username', 'admin')), 500

# ================================
# INICIALIZACIÓN
# ================================

def inicializar():
    """Inicializar aplicación"""
    init_database()
    print("🚀 Sistema de Inventario v2.0 iniciado correctamente")

# Inicializar al importar
inicializar()

if __name__ == '__main__':
    print("🚀 Sistema de Inventario v2.0 - Versión Simplificada")
    print("📱 URL: http://localhost:5000")
    print("👤 Usuario: admin | Contraseña: admin123")
    print("🔧 Versión: Simplificada con Flask básico")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)