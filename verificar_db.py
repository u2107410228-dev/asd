#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para verificar y crear la base de datos si es necesario
"""

import os
import sqlite3

def verificar_base_datos():
    """Verificar si la base de datos existe"""
    if os.path.exists('inventario.db'):
        print("Base de datos inventario.db encontrada")
        return True
    else:
        print("Base de datos inventario.db NO encontrada")
        return False

def crear_base_datos():
    """Crear la base de datos usando el script crear_base_datos_simple.py"""
    try:
        print("Ejecutando crear_base_datos_simple.py...")
        exec(open('crear_base_datos_simple.py').read())
        print("Base de datos creada exitosamente")
        return True
    except Exception as e:
        print(f"Error creando base de datos: {e}")
        return False

def main():
    print("=== VERIFICADOR DE BASE DE DATOS ===")
    
    if not verificar_base_datos():
        print("Creando base de datos...")
        crear_base_datos()
    
    print("\n=== VERIFICACION COMPLETADA ===")

if __name__ == "__main__":
    main()