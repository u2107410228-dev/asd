from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return '<h1>🚀 Sistema de Control de Inventario</h1><p>Aplicación funcionando correctamente.</p>'

if __name__ == '__main__':
    print('Iniciando Flask en puerto 5000...')
    app.run(debug=True, host='0.0.0.0', port=5000)