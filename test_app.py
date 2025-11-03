#!/usr/bin/env python3
"""
Script simple para probar solo la aplicación Flask
Sin importaciones problemáticas
"""

from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <h1>🚀 Sistema de Control de Inventario</h1>
    <p>La aplicación está funcionando correctamente.</p>
    <p><a href="/productos">Ver Productos</a></p>
    <p><a href="/movimiento">Registrar Movimiento</a></p>
    '''

@app.route('/productos')
def productos():
    return '''
    <h1>📦 Productos</h1>
    <p>Lista de productos - Esta es una página de prueba.</p>
    <p><a href="/">Volver al Inicio</a></p>
    '''

@app.route('/movimiento')
def movimiento():
    return '''
    <h1>📋 Registrar Movimiento</h1>
    <p>Formulario de movimiento - Esta es una página de prueba.</p>
    <p><a href="/">Volver al Inicio</a></p>
    '''

if __name__ == '__main__':
    print("🚀 Iniciando Sistema de Control de Inventario (Versión de Prueba)")
    print("🌐 URL: http://localhost:5000")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)