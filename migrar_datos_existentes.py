#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para migrar datos existentes desde archivos Excel
"""

import pandas as pd
import sqlite3
import re
import os
from datetime import datetime

def limpiar_numero(numero):
    """Limpia y normaliza el número de producto"""
    if pd.isna(numero):
        return None
    numero = str(numero).strip()
    # Remover espacios extra y caracteres especiales
    numero = re.sub(r'\s+', '', numero)
    return numero

def limpiar_descripcion(descripcion):
    """Limpia la descripción del producto"""
    if pd.isna(descripcion):
        return ""
    return str(descripcion).strip()

def limpiar_ubicacion(ubicacion):
    """Limpia y valida el código de ubicación"""
    if pd.isna(ubicacion):
        return None
    ubicacion = str(ubicacion).strip()
    # Validar formato básico (ej: B1-1-01-0)
    if re.match(r'^[A-Z]\d-\d-\d{2}-\d$', ubicacion):
        return ubicacion
    return None

def determinar_categoria(descripcion):
    """Determina la categoría basada en la descripción"""
    descripcion = descripcion.upper()
    
    if any(palabra in descripcion for palabra in ['VÁLVULA', 'VALVULA', 'VÁLV']):
        return 'Válvulas'
    elif any(palabra in descripcion for palabra in ['TORNILLO', 'TUERCA', 'DIN']):
        return 'Tornillería'
    elif any(palabra in descripcion for palabra in ['BOMBA']):
        return 'Bombas'
    elif any(palabra in descripcion for palabra in ['ELECTRICO', 'ELÉCTRICO', 'MOTOR']):
        return 'Eléctrico'
    elif any(palabra in descripcion for palabra in ['BASE', 'CILINDRO', 'ARGOLLA', 'BIELA']):
        return 'Accesorios'
    elif any(palabra in descripcion for palabra in ['HERRAMIENTA', 'LLAVE']):
        return 'Herramientas'
    else:
        return 'Otros'

def crear_ubicacion_en_db(codigo_ubicacion, conn):
    """Crea una ubicación en la base de datos si no existe"""
    cursor = conn.cursor()
    
    # Parsear el código de ubicación (ej: B1-1-01-0)
    match = re.match(r'^([A-Z]\d)-(\d)-(\d{2})-(\d)$', codigo_ubicacion)
    if not match:
        return None
    
    zona_codigo = match.group(1)  # B1
    estante_num = int(match.group(2))  # 1
    columna = int(match.group(3))  # 01 -> 1
    nivel = int(match.group(4))  # 0
    
    # Buscar zona
    cursor.execute('SELECT id FROM zonas WHERE codigo = ?', (zona_codigo,))
    zona_row = cursor.fetchone()
    if not zona_row:
        return None
    zona_id = zona_row[0]
    
    # Buscar estantería
    codigo_estante = f"{zona_codigo}-{estante_num}"
    cursor.execute('SELECT id FROM estanterias WHERE zona_id = ? AND codigo_estante = ?', 
                  (zona_id, codigo_estante))
    estanteria_row = cursor.fetchone()
    if not estanteria_row:
        return None
    estanteria_id = estanteria_row[0]
    
    # Buscar o crear ubicación
    cursor.execute('''
    SELECT id FROM ubicaciones 
    WHERE estanteria_id = ? AND columna = ? AND nivel = ?
    ''', (estanteria_id, columna, nivel))
    
    ubicacion_row = cursor.fetchone()
    if ubicacion_row:
        return ubicacion_row[0]
    
    # Crear nueva ubicación
    cursor.execute('''
    INSERT INTO ubicaciones (estanteria_id, columna, nivel, codigo_completo)
    VALUES (?, ?, ?, ?)
    ''', (estanteria_id, columna, nivel, codigo_ubicacion))
    
    return cursor.lastrowid

def migrar_datos():
    """Migra todos los datos desde los archivos Excel"""
    
    print("🔄 Iniciando migración de datos existentes...")
    
    # Conectar a la base de datos
    conn = sqlite3.connect('inventario.db')
    cursor = conn.cursor()
    
    # Obtener categorías existentes
    cursor.execute('SELECT id, nombre FROM categorias')
    categorias = {nombre: id_cat for id_cat, nombre in cursor.fetchall()}
    
    productos_migrados = 0
    productos_sin_ubicacion = 0
    
    archivos_excel = [
        'user_input_files/Control_Productos_Estanterias.xlsx',
        'user_input_files/Proyec_Almacen_Zonas_Produc_01.xlsx'
    ]
    
    for archivo in archivos_excel:
        if not os.path.exists(archivo):
            print(f"⚠️ Archivo no encontrado: {archivo}")
            continue
            
        print(f"\n📄 Procesando: {archivo}")
        
        try:
            # Leer todas las hojas
            excel_file = pd.ExcelFile(archivo)
            
            for sheet_name in excel_file.sheet_names:
                print(f"   📋 Procesando hoja: {sheet_name}")
                
                # Leer la hoja
                df = pd.read_excel(archivo, sheet_name=sheet_name)
                
                # Limpiar nombres de columnas
                df.columns = df.columns.str.strip()
                
                # Detectar las columnas relevantes
                columnas_producto = []
                for col in df.columns:
                    if 'nº' in str(col).lower() or 'numero' in str(col).lower() or str(col).isdigit():
                        columnas_producto.append(col)
                
                if not columnas_producto:
                    # Buscar por posición
                    if len(df.columns) >= 3:
                        columnas_producto = [df.columns[0], df.columns[1], df.columns[2]]
                    else:
                        continue
                
                # Procesar filas
                for index, row in df.iterrows():
                    try:
                        # Extraer datos
                        numero = None
                        descripcion = ""
                        ubicacion = None
                        inventario = None
                        
                        # Buscar número de producto
                        for col in columnas_producto:
                            if col in row:
                                val = limpiar_numero(row[col])
                                if val and val.isalnum():
                                    numero = val
                                    break
                        
                        if not numero:
                            continue
                        
                        # Buscar descripción
                        for col in df.columns:
                            if 'descripcion' in str(col).lower() or 'descripción' in str(col).lower():
                                if col in row and not pd.isna(row[col]):
                                    descripcion = limpiar_descripcion(row[col])
                                    break
                        
                        if not descripcion and len(columnas_producto) >= 2:
                            descripcion = limpiar_descripcion(row[columnas_producto[1]])
                        
                        # Buscar ubicación
                        for col in df.columns:
                            if 'estante' in str(col).lower() or 'ubicacion' in str(col).lower():
                                if col in row and not pd.isna(row[col]):
                                    ubicacion = limpiar_ubicacion(row[col])
                                    break
                        
                        # Buscar inventario
                        for col in df.columns:
                            if 'inventario' in str(col).lower() or col in ['Inventario']:
                                if col in row and not pd.isna(row[col]):
                                    try:
                                        inventario = int(float(row[col]))
                                    except:
                                        inventario = 0
                                    break
                        
                        if not numero or not descripcion:
                            continue
                        
                        # Determinar categoría
                        categoria_nombre = determinar_categoria(descripcion)
                        categoria_id = categorias.get(categoria_nombre)
                        
                        # Crear ubicación si existe
                        ubicacion_id = None
                        if ubicacion:
                            ubicacion_id = crear_ubicacion_en_db(ubicacion, conn)
                            if not ubicacion_id:
                                productos_sin_ubicacion += 1
                        
                        # Insertar producto
                        cursor.execute('''
                        INSERT OR REPLACE INTO productos 
                        (numero, descripcion, categoria_id, ubicacion_id, cantidad_actual, 
                         fecha_actualizacion, activo)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        ''', (
                            numero, 
                            descripcion, 
                            categoria_id, 
                            ubicacion_id, 
                            inventario or 0,
                            datetime.now(),
                            1
                        ))
                        
                        productos_migrados += 1
                        
                        if productos_migrados % 100 == 0:
                            print(f"   ✅ Migrados {productos_migrados} productos...")
                            
                    except Exception as e:
                        print(f"   ⚠️ Error procesando fila {index}: {e}")
                        continue
                        
        except Exception as e:
            print(f"   ❌ Error procesando archivo {archivo}: {e}")
            continue
    
    conn.commit()
    conn.close()
    
    print(f"\n🎉 Migración completada!")
    print(f"📊 Productos migrados: {productos_migrados}")
    print(f"📍 Productos sin ubicación: {productos_sin_ubicacion}")
    
    return productos_migrados, productos_sin_ubicacion

def generar_estadisticas():
    """Genera estadísticas de la migración"""
    conn = sqlite3.connect('inventario.db')
    cursor = conn.cursor()
    
    print("\n📈 ESTADÍSTICAS DE LA BASE DE DATOS")
    print("=" * 40)
    
    # Total de productos
    cursor.execute('SELECT COUNT(*) FROM productos WHERE activo = 1')
    total_productos = cursor.fetchone()[0]
    print(f"📦 Total de productos: {total_productos}")
    
    # Productos por categoría
    cursor.execute('''
    SELECT c.nombre, COUNT(p.id) as cantidad 
    FROM categorias c 
    LEFT JOIN productos p ON c.id = p.categoria_id AND p.activo = 1 
    GROUP BY c.id, c.nombre 
    ORDER BY cantidad DESC
    ''')
    
    print("\n📂 Productos por categoría:")
    for categoria, cantidad in cursor.fetchall():
        print(f"   {categoria}: {cantidad}")
    
    # Productos por zona
    cursor.execute('''
    SELECT z.codigo, COUNT(p.id) as cantidad 
    FROM zonas z 
    LEFT JOIN estanterias e ON z.id = e.zona_id 
    LEFT JOIN ubicaciones u ON e.id = u.estanteria_id 
    LEFT JOIN productos p ON u.id = p.ubicacion_id AND p.activo = 1 
    WHERE z.activa = 1 
    GROUP BY z.id, z.codigo 
    ORDER BY cantidad DESC
    ''')
    
    print("\n🏢 Productos por zona:")
    for zona, cantidad in cursor.fetchall():
        print(f"   Zona {zona}: {cantidad}")
    
    # Top productos más abundantes
    cursor.execute('''
    SELECT p.numero, p.descripcion, p.cantidad_actual 
    FROM productos p 
    WHERE p.activo = 1 AND p.cantidad_actual > 0 
    ORDER BY p.cantidad_actual DESC 
    LIMIT 10
    ''')
    
    print("\n🔝 Top 10 productos con mayor inventario:")
    for numero, desc, cantidad in cursor.fetchall():
        print(f"   {numero}: {cantidad} unidades")
    
    conn.close()

def main():
    """Función principal"""
    print("🚀 MIGRACIÓN DE DATOS EXISTENTES")
    print("=" * 35)
    
    if not os.path.exists('inventario.db'):
        print("❌ Error: No se encontró la base de datos. Ejecuta primero crear_base_datos_inventario.py")
        return
    
    try:
        productos_migrados, productos_sin_ubicacion = migrar_datos()
        generar_estadisticas()
        
        print(f"\n✅ Migración exitosa!")
        print(f"💾 Base de datos actualizada con {productos_migrados} productos")
        
    except Exception as e:
        print(f"❌ Error durante la migración: {e}")

if __name__ == "__main__":
    main()