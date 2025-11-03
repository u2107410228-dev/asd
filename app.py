#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Control de Inventario - Aplicación Web Multiplataforma Mejorado
Versión 2.0 con arquitectura moderna, seguridad avanzada y PWA completa
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session, send_file, abort
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_required, login_user, logout_user, current_user, UserMixin
from flask_wtf import FlaskForm, CSRFProtect
from flask_migrate import Migrate
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import sqlite3
import os
import json
import csv
import zipfile
import io
import hashlib
from datetime import datetime, timedelta
import uuid
import logging
from functools import wraps
import redis
from celery import Celery
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import base64
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
import traceback

app = Flask(__name__)
app.secret_key = 'inventario_secreto_2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventario.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Configurar Flask-Login (temporalmente comentado)
# login_manager = LoginManager()
# login_manager.init_app(app)
# login_manager.login_view = 'login'
# login_manager.login_message = 'Por favor inicia sesión para acceder a esta página.'
# login_manager.login_message_category = 'warning'

# Modelo de usuario para Flask-Login (temporalmente comentado)
# class User(db.Model):
#     __tablename__ = 'usuarios'
#     
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(50), unique=True, nullable=False)
#     nombre = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(100), unique=True)
#     password_hash = db.Column(db.String(255), nullable=False)
#     rol = db.Column(db.String(20), default='OPERADOR')
#     activo = db.Column(db.Integer, default=1)
#     ultimo_acceso = db.Column(db.DateTime)
#     fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
#     
#     def get_id(self):
#         return str(self.id)
#     
#     @property
#     def is_active(self):
#         return self.activo == 1
#     
#     @property 
#     def is_authenticated(self):
#         return True
#     
#     def check_password(self, password):
#         """Verificar contraseña (implementación básica)"""
#         import hashlib
#         return self.password_hash == hashlib.sha256(password.encode()).hexdigest()

# @login_manager.user_loader
# def load_user(user_id):
#     """Cargar usuario por ID"""
#     try:
#         return User.query.get(int(user_id))
#     except:
#         return None

# Configuración de la aplicación
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

def init_database():
    """Inicializar la base de datos si no existe"""
    if not os.path.exists('inventario.db'):
        print("⚠️ Base de datos no encontrada. Ejecuta primero:")
        print("   python INSTALAR_TODO.py")
        return False
    return True

def get_db_connection():
    """Obtener conexión a la base de datos"""
    conn = sqlite3.connect('inventario.db')
    conn.row_factory = sqlite3.Row
    return conn

# === RUTAS PRINCIPALES ===

@app.route('/')
def dashboard():
    """Dashboard principal"""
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
    
    # Productos por zona
    stats['productos_por_zona'] = conn.execute('''
    SELECT z.codigo, COUNT(p.id) as cantidad 
    FROM zonas z 
    LEFT JOIN estanterias e ON z.id = e.zona_id 
    LEFT JOIN ubicaciones u ON e.id = u.estanteria_id 
    LEFT JOIN productos p ON u.id = p.ubicacion_id AND p.activo = 1 
    WHERE z.activa = 1 
    GROUP BY z.id, z.codigo 
    ORDER BY cantidad DESC
    ''').fetchall()
    
    # Productos recientes (últimas 24 horas)
    stats['productos_recientes'] = conn.execute('''
    SELECT p.numero, p.descripcion, p.cantidad_actual, z.codigo as zona
    FROM productos p 
    LEFT JOIN ubicaciones u ON p.ubicacion_id = u.id
    LEFT JOIN estanterias e ON u.estanteria_id = e.id
    LEFT JOIN zonas z ON e.zona_id = z.id
    WHERE p.activo = 1 
    ORDER BY p.fecha_actualizacion DESC 
    LIMIT 10
    ''').fetchall()
    
    conn.close()
    
    return render_template('dashboard.html', stats=stats)

@app.route('/productos')
def listar_productos():
    """Listar productos con filtros"""
    conn = get_db_connection()
    
    # Parámetros de búsqueda y filtros
    busqueda = request.args.get('busqueda', '').strip()
    categoria = request.args.get('categoria', '')
    zona = request.args.get('zona', '')
    stock_bajo = request.args.get('stock_bajo', '')
    
    # Construir consulta
    query = '''
    SELECT p.*, c.nombre as categoria_nombre, z.codigo as zona_codigo, 
           u.codigo_completo as ubicacion_codigo, e.codigo_estante
    FROM productos p
    LEFT JOIN categorias c ON p.categoria_id = c.id
    LEFT JOIN ubicaciones u ON p.ubicacion_id = u.id
    LEFT JOIN estanterias e ON u.estanteria_id = e.id
    LEFT JOIN zonas z ON e.zona_id = z.id
    WHERE p.activo = 1
    '''
    params = []
    
    if busqueda:
        query += ' AND (p.numero LIKE ? OR p.descripcion LIKE ?)'
        params.extend([f'%{busqueda}%', f'%{busqueda}%'])
    
    if categoria:
        query += ' AND c.nombre = ?'
        params.append(categoria)
    
    if zona:
        query += ' AND z.codigo = ?'
        params.append(zona)
    
    if stock_bajo:
        query += ' AND p.cantidad_actual <= p.cantidad_minima'
    
    query += ' ORDER BY p.numero'
    
    productos = conn.execute(query, params).fetchall()
    
    # Obtener listas para filtros
    categorias = conn.execute('SELECT nombre FROM categorias WHERE activa = 1 ORDER BY nombre').fetchall()
    zonas = conn.execute('SELECT codigo FROM zonas WHERE activa = 1 ORDER BY codigo').fetchall()
    
    conn.close()
    
    return render_template('productos.html', productos=productos, 
                         categorias=categorias, zonas=zonas)

@app.route('/producto/<int:producto_id>')
def detalle_producto(producto_id):
    """Ver detalle de un producto"""
    conn = get_db_connection()
    
    # Información del producto
    producto = conn.execute('''
    SELECT p.*, c.nombre as categoria_nombre, c.color_codigo,
           u.codigo_completo as ubicacion_codigo, e.codigo_estante,
           z.codigo as zona_codigo, z.nombre as zona_nombre
    FROM productos p
    LEFT JOIN categorias c ON p.categoria_id = c.id
    LEFT JOIN ubicaciones u ON p.ubicacion_id = u.id
    LEFT JOIN estanterias e ON u.estanteria_id = e.id
    LEFT JOIN zonas z ON e.zona_id = z.id
    WHERE p.id = ? AND p.activo = 1
    ''', (producto_id,)).fetchone()
    
    if not producto:
        flash('Producto no encontrado', 'error')
        return redirect(url_for('listar_productos'))
    
    # Historial de movimientos
    movimientos = conn.execute('''
    SELECT m.*, uo.codigo_completo as ubicacion_origen, 
           ud.codigo_completo as ubicacion_destino
    FROM movimientos m
    LEFT JOIN ubicaciones uo ON m.ubicacion_origen_id = uo.id
    LEFT JOIN ubicaciones ud ON m.ubicacion_destino_id = ud.id
    WHERE m.producto_id = ?
    ORDER BY m.fecha_movimiento DESC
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

@app.route('/nuevo_producto', methods=['GET', 'POST'])
def nuevo_producto():
    """Crear nuevo producto"""
    conn = get_db_connection()
    
    if request.method == 'POST':
        numero = request.form['numero'].strip()
        descripcion = request.form['descripcion'].strip()
        categoria_id = request.form.get('categoria_id')
        ubicacion_codigo = request.form.get('ubicacion_codigo', '').strip()
        cantidad_actual = int(request.form.get('cantidad_actual', 0))
        cantidad_minima = int(request.form.get('cantidad_minima', 0))
        unidad_medida = request.form.get('unidad_medida', 'UNIDAD')
        precio_unitario = float(request.form.get('precio_unitario', 0))
        observaciones = request.form.get('observaciones', '')
        
        if not numero or not descripcion:
            flash('Número y descripción son obligatorios', 'error')
        else:
            # Validar que no exista el número
            existing = conn.execute('SELECT id FROM productos WHERE numero = ?', (numero,)).fetchone()
            if existing:
                flash('Ya existe un producto con ese número', 'error')
            else:
                # Obtener ubicación ID
                ubicacion_id = None
                if ubicacion_codigo:
                    ubicacion_id = conn.execute(
                        'SELECT id FROM ubicaciones WHERE codigo_completo = ?', 
                        (ubicacion_codigo,)
                    ).fetchone()
                    ubicacion_id = ubicacion_id[0] if ubicacion_id else None
                
                # Crear producto
                conn.execute('''
                INSERT INTO productos (numero, descripcion, categoria_id, ubicacion_id, 
                                     cantidad_actual, cantidad_minima, unidad_medida, 
                                     precio_unitario, observaciones, fecha_actualizacion)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (numero, descripcion, categoria_id, ubicacion_id, 
                      cantidad_actual, cantidad_minima, unidad_medida, 
                      precio_unitario, observaciones, datetime.now()))
                
                conn.commit()
                flash('Producto creado exitosamente', 'success')
                return redirect(url_for('listar_productos'))
    
    # Obtener datos para el formulario
    categorias = conn.execute('SELECT * FROM categorias WHERE activa = 1 ORDER BY nombre').fetchall()
    ubicaciones = conn.execute('''
    SELECT u.codigo_completo, z.codigo as zona, e.codigo_estante, u.columna, u.nivel
    FROM ubicaciones u
    JOIN estanterias e ON u.estanteria_id = e.id
    JOIN zonas z ON e.zona_id = z.id
    WHERE u.disponible = 1
    ORDER BY z.codigo, e.codigo_estante, u.columna, u.nivel
    ''').fetchall()
    
    conn.close()
    
    return render_template('nuevo_producto.html', categorias=categorias, ubicaciones=ubicaciones)

@app.route('/editar_producto/<int:producto_id>', methods=['GET', 'POST'])
def editar_producto(producto_id):
    """Editar producto existente"""
    conn = get_db_connection()
    
    # Obtener producto
    producto = conn.execute('SELECT * FROM productos WHERE id = ? AND activo = 1', 
                           (producto_id,)).fetchone()
    
    if not producto:
        flash('Producto no encontrado', 'error')
        return redirect(url_for('listar_productos'))
    
    if request.method == 'POST':
        numero = request.form['numero'].strip()
        descripcion = request.form['descripcion'].strip()
        categoria_id = request.form.get('categoria_id')
        ubicacion_codigo = request.form.get('ubicacion_codigo', '').strip()
        cantidad_actual = int(request.form.get('cantidad_actual', 0))
        cantidad_minima = int(request.form.get('cantidad_minima', 0))
        cantidad_maxima = int(request.form.get('cantidad_maxima', 1000))
        unidad_medida = request.form.get('unidad_medida', 'UNIDAD')
        precio_unitario = float(request.form.get('precio_unitario', 0))
        observaciones = request.form.get('observaciones', '')
        
        if not numero or not descripcion:
            flash('Número y descripción son obligatorios', 'error')
        else:
            # Validar número único
            existing = conn.execute(
                'SELECT id FROM productos WHERE numero = ? AND id != ?', 
                (numero, producto_id)
            ).fetchone()
            
            if existing:
                flash('Ya existe otro producto con ese número', 'error')
            else:
                # Obtener ubicación ID
                ubicacion_id = None
                if ubicacion_codigo:
                    ubicacion_id = conn.execute(
                        'SELECT id FROM ubicaciones WHERE codigo_completo = ?', 
                        (ubicacion_codigo,)
                    ).fetchone()
                    ubicacion_id = ubicacion_id[0] if ubicacion_id else None
                
                # Actualizar producto
                conn.execute('''
                UPDATE productos SET numero=?, descripcion=?, categoria_id=?, ubicacion_id=?,
                                    cantidad_actual=?, cantidad_minima=?, cantidad_maxima=?, 
                                    unidad_medida=?, precio_unitario=?, observaciones=?,
                                    fecha_actualizacion=?
                WHERE id=?
                ''', (numero, descripcion, categoria_id, ubicacion_id,
                      cantidad_actual, cantidad_minima, cantidad_maxima,
                      unidad_medida, precio_unitario, observaciones, 
                      datetime.now(), producto_id))
                
                conn.commit()
                flash('Producto actualizado exitosamente', 'success')
                return redirect(url_for('detalle_producto', producto_id=producto_id))
    
    # Obtener datos para el formulario
    categorias = conn.execute('SELECT * FROM categorias WHERE activa = 1 ORDER BY nombre').fetchall()
    ubicaciones = conn.execute('''
    SELECT u.codigo_completo, z.codigo as zona, e.codigo_estante, u.columna, u.nivel
    FROM ubicaciones u
    JOIN estanterias e ON u.estanteria_id = e.id
    JOIN zonas z ON e.zona_id = z.id
    WHERE u.disponible = 1
    ORDER BY z.codigo, e.codigo_estante, u.columna, u.nivel
    ''').fetchall()
    
    conn.close()
    
    return render_template('editar_producto.html', producto=producto, 
                         categorias=categorias, ubicaciones=ubicaciones)

@app.route('/movimiento', methods=['GET', 'POST'])
def nuevo_movimiento():
    """Registrar nuevo movimiento"""
    conn = get_db_connection()
    
    if request.method == 'POST':
        producto_id = request.form['producto_id']
        tipo_movimiento = request.form['tipo_movimiento']
        cantidad = int(request.form['cantidad'])
        motivo = request.form.get('motivo', '')
        usuario = request.form.get('usuario', 'usuario_sistema')
        documento_ref = request.form.get('documento_referencia', '')
        
        # Obtener producto actual
        producto = conn.execute('SELECT * FROM productos WHERE id = ? AND activo = 1', 
                               (producto_id,)).fetchone()
        
        if not producto:
            flash('Producto no encontrado', 'error')
            return redirect(url_for('nuevo_movimiento'))
        
        cantidad_anterior = producto['cantidad_actual']
        
        # Calcular nueva cantidad
        if tipo_movimiento == 'ENTRADA':
            cantidad_nueva = cantidad_anterior + cantidad
        elif tipo_movimiento == 'SALIDA':
            cantidad_nueva = max(0, cantidad_anterior - cantidad)
        elif tipo_movimiento == 'AJUSTE':
            cantidad_nueva = cantidad
        else:
            flash('Tipo de movimiento inválido', 'error')
            return redirect(url_for('nuevo_movimiento'))
        
        # Actualizar producto
        conn.execute('''
        UPDATE productos SET cantidad_actual=?, fecha_ultimo_movimiento=?, fecha_actualizacion=?
        WHERE id=?
        ''', (cantidad_nueva, datetime.now(), datetime.now(), producto_id))
        
        # Registrar movimiento
        conn.execute('''
        INSERT INTO movimientos (producto_id, tipo_movimiento, cantidad, 
                               cantidad_anterior, cantidad_nueva, motivo, 
                               usuario, documento_referencia)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (producto_id, tipo_movimiento, cantidad, cantidad_anterior, 
              cantidad_nueva, motivo, usuario, documento_ref))
        
        conn.commit()
        flash('Movimiento registrado exitosamente', 'success')
        return redirect(url_for('detalle_producto', producto_id=producto_id))
    
    # Obtener productos activos
    productos = conn.execute('''
    SELECT p.id, p.numero, p.descripcion, p.cantidad_actual
    FROM productos p 
    WHERE p.activo = 1
    ORDER BY p.numero
    ''').fetchall()
    
    conn.close()
    
    return render_template('movimiento.html', productos=productos)

@app.route('/buscar')
def buscar_productos():
    """API para búsqueda de productos"""
    busqueda = request.args.get('q', '').strip()
    
    if not busqueda:
        return jsonify([])
    
    conn = get_db_connection()
    
    productos = conn.execute('''
    SELECT p.id, p.numero, p.descripcion, p.cantidad_actual, 
           z.codigo as zona, u.codigo_completo as ubicacion
    FROM productos p
    LEFT JOIN ubicaciones u ON p.ubicacion_id = u.id
    LEFT JOIN estanterias e ON u.estanteria_id = e.id
    LEFT JOIN zonas z ON e.zona_id = z.id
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
            'cantidad': producto['cantidad_actual'],
            'zona': producto['zona'],
            'ubicacion': producto['ubicacion']
        })
    
    return jsonify(resultados)

@app.route('/estadisticas')
def estadisticas():
    """Página de estadísticas"""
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
    SELECT p.numero, p.descripcion, p.cantidad_actual, p.cantidad_minima,
           z.codigo as zona, u.codigo_completo as ubicacion
    FROM productos p
    LEFT JOIN ubicaciones u ON p.ubicacion_id = u.id
    LEFT JOIN estanterias e ON u.estanteria_id = e.id
    LEFT JOIN zonas z ON e.zona_id = z.id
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
    conn = get_db_connection()
    
    # Obtener todos los productos con ubicación para mostrar en el mapa
    productos_mapa = conn.execute('''
    SELECT p.id, p.numero, p.descripcion, p.cantidad_actual,
           z.codigo as zona, e.codigo_estante, u.columna, u.nivel,
           u.codigo_completo as ubicacion_codigo
    FROM productos p
    JOIN ubicaciones u ON p.ubicacion_id = u.id
    JOIN estanterias e ON u.estanteria_id = e.id
    JOIN zonas z ON e.zona_id = z.id
    WHERE p.activo = 1
    ORDER BY z.codigo, e.codigo_estante, u.columna, u.nivel
    ''').fetchall()
    
    # Agrupar por zona
    mapa_zonas = {}
    for producto in productos_mapa:
        zona = producto['zona']
        if zona not in mapa_zonas:
            mapa_zonas[zona] = {
                'nombre': zona,
                'estanterias': {}
            }
        
        estante = producto['codigo_estante']
        if estante not in mapa_zonas[zona]['estanterias']:
            mapa_zonas[zona]['estanterias'][estante] = {
                'columnas': 5,
                'niveles': 4,
                'productos': {}
            }
        
        # Mapear producto a posición
        columna = producto['columna']
        nivel = producto['nivel']
        posicion = f"{columna}-{nivel}"
        
        mapa_zonas[zona]['estanterias'][estante]['productos'][posicion] = {
            'id': producto['id'],
            'numero': producto['numero'],
            'descripcion': producto['descripcion'][:50] + '...' if len(producto['descripcion']) > 50 else producto['descripcion'],
            'cantidad': producto['cantidad_actual'],
            'ubicacion': producto['ubicacion_codigo']
        }
    
    conn.close()
    
    return render_template('mapa_almacen.html', mapa_zonas=mapa_zonas)

# === MANEJO DE ERRORES ===

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

# === INTEGRACIÓN CON NAVISION ===

# Variables globales para mantener el estado de la integración
navision_sync_instance = None
navision_config = None

@app.route('/navision')
# @login_required (comentado temporalmente - requiere Flask-Login)
def navision_dashboard():
    """Dashboard de integración con Navision"""
    conn = get_db_connection()
    
    # Verificar si existe configuración de Navision
    navision_status = {
        "configured": os.path.exists('navision_config.json'),
        "connected": False,
        "sync_running": False,
        "last_sync": None
    }
    
    if navision_status["configured"]:
        try:
            with open('navision_config.json', 'r') as f:
                global navision_config
                navision_config = json.load(f)
                
            # Crear instancia de Navision para verificar conexión
            navision = NavisionConnector(navision_config)
            navision_status["connected"] = navision.authenticate()
            
            # Verificar estado de sincronización
            if navision_sync_instance:
                sync_status = navision_sync_instance.get_sync_status()
                navision_status.update(sync_status)
                
        except Exception as e:
            navision_status["error"] = str(e)
    
    return render_template('navision_dashboard.html', navision_status=navision_status)

@app.route('/navision/configurar', methods=['GET', 'POST'])
# @login_required (comentado temporalmente - requiere Flask-Login)
def configurar_navision():
    """Configurar integración con Navision"""
    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            config_data = {
                "type": request.form.get('navision_type'),
                "base_url": request.form.get('base_url'),
                "authentication": {
                    "method": request.form.get('auth_method'),
                    "client_id": request.form.get('client_id'),
                    "client_secret": request.form.get('client_secret'),
                    "tenant_id": request.form.get('tenant_id'),
                    "username": request.form.get('username'),
                    "password": request.form.get('password'),
                    "access_token": request.form.get('access_token'),
                    "environment_id": request.form.get('environment_id')
                },
                "company_id": request.form.get('company_id'),
                "sync_interval": int(request.form.get('sync_interval', 300))
            }
            
            # Limpiar campos vacíos
            auth_data = config_data["authentication"]
            config_data["authentication"] = {k: v for k, v in auth_data.items() if v}
            
            # Guardar configuración
            with open('navision_config.json', 'w') as f:
                json.dump(config_data, f, indent=2)
            
            flash('✅ Configuración de Navision guardada correctamente', 'success')
            return redirect(url_for('navision_dashboard'))
            
        except Exception as e:
            flash(f'❌ Error guardando configuración: {e}', 'error')
    
    # Cargar configuración existente
    existing_config = {}
    if os.path.exists('navision_config.json'):
        with open('navision_config.json', 'r') as f:
            existing_config = json.load(f)
    
    return render_template('navision_config.html', config=existing_config)

@app.route('/navision/probar-conexion', methods=['POST'])
# @login_required (comentado temporalmente - requiere Flask-Login)
def probar_conexion_navision():
    """Probar conexión con Navision"""
    try:
        if not os.path.exists('navision_config.json'):
            return jsonify({"success": False, "error": "Configuración no encontrada"})
        
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        navision = NavisionConnector(config)
        
        if navision.authenticate():
            # Probar obtener productos
            items = navision.get_items()
            
            return jsonify({
                "success": True, 
                "message": "Conexión exitosa",
                "items_count": len(items)
            })
        else:
            return jsonify({"success": False, "error": "No se pudo autenticar"})
            
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/navision/sincronizar')
# @login_required (comentado temporalmente - requiere Flask-Login)
def sincronizar_navision():
    """Ejecutar sincronización manual"""
    try:
        if not os.path.exists('navision_config.json'):
            flash('❌ Configuración de Navision no encontrada', 'error')
            return redirect(url_for('navision_dashboard'))
        
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        # Crear instancia de sincronización
        sync = NavisionSync('inventario.db', config)
        
        # Ejecutar sincronización
        result = sync.sync_inventory_from_navision()
        
        if "error" not in result:
            flash(f'✅ Sincronización completada: {result}', 'success')
        else:
            flash(f'❌ Error en sincronización: {result["error"]}', 'error')
            
    except Exception as e:
        flash(f'❌ Error ejecutando sincronización: {e}', 'error')
    
    return redirect(url_for('navision_dashboard'))

@app.route('/navision/iniciar-auto', methods=['POST'])
# @login_required (comentado temporalmente - requiere Flask-Login)
def iniciar_sincronizacion_automatica():
    """Iniciar sincronización automática"""
    global navision_sync_instance
    
    try:
        if not os.path.exists('navision_config.json'):
            return jsonify({"success": False, "error": "Configuración no encontrada"})
        
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        # Crear instancia de sincronización
        navision_sync_instance = NavisionSync('inventario.db', config)
        navision_sync_instance.start_sync(config.get('sync_interval', 300))
        
        return jsonify({"success": True, "message": "Sincronización automática iniciada"})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/navision/detener-auto', methods=['POST'])
# @login_required (comentado temporalmente - requiere Flask-Login)
def detener_sincronizacion_automatica():
    """Detener sincronización automática"""
    global navision_sync_instance
    
    try:
        if navision_sync_instance:
            navision_sync_instance.stop_sync()
            navision_sync_instance = None
            return jsonify({"success": True, "message": "Sincronización automática detenida"})
        else:
            return jsonify({"success": False, "error": "No hay sincronización activa"})
            
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/navision/producto/<numero>/sincronizar', methods=['POST'])
# @login_required (comentado temporalmente - requiere Flask-Login)
def sincronizar_producto_navision(numero):
    """Sincronizar un producto específico con Navision"""
    try:
        if not os.path.exists('navision_config.json'):
            return jsonify({"success": False, "error": "Configuración no encontrada"})
        
        with open('navision_config.json', 'r') as f:
            config = json.load(f)
        
        # Crear instancia de sincronización
        sync = NavisionSync('inventario.db', config)
        
        # Sincronizar producto específico
        success = sync.sync_local_to_navision(numero)
        
        if success:
            return jsonify({"success": True, "message": f"Producto {numero} sincronizado"})
        else:
            return jsonify({"success": False, "error": f"No se pudo sincronizar producto {numero}"})
            
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/navision/status')
# @login_required (comentado temporalmente - requiere Flask-Login)
def navision_status():
    """Obtener estado actual de la integración"""
    status = {
        "configured": os.path.exists('navision_config.json'),
        "sync_running": navision_sync_instance is not None and navision_sync_instance.is_syncing,
        "last_sync": getattr(navision_sync_instance, 'last_sync_time', None) if navision_sync_instance else None
    }
    
    if status["configured"]:
        try:
            with open('navision_config.json', 'r') as f:
                config = json.load(f)
            
            navision = NavisionConnector(config)
            status["navision_connected"] = navision.authenticate()
        except:
            status["navision_connected"] = False
    
    return jsonify(status)

# === UTILIDADES ===

def login_required(f):
    """Decorador para requerir login"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

if __name__ == '__main__':
    print("🚀 Iniciando Sistema de Control de Inventario")
    print("📱 Accesible desde cualquier dispositivo (móvil, tablet, PC)")
    print("🌐 URL: http://localhost:5000")
    print("👤 Usuario: admin | Contraseña: admin123")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)