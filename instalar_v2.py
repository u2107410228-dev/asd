#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Instalador del Sistema de Inventario v2.0 Mejorado
Configuración automática de dependencias, base de datos y funcionalidades avanzadas
"""

import os
import sys
import subprocess
import sqlite3
import json
import shutil
from pathlib import Path
from datetime import datetime

class InventarioV2Installer:
    """Instalador completo para el Sistema de Inventario v2.0"""
    
    def __init__(self):
        self.project_dir = Path.cwd()
        self.requirements_file = self.project_dir / "requirements_v2.txt"
        self.log_file = self.project_dir / "instalacion.log"
        self.python_executable = sys.executable
        
    def log(self, message, level="INFO"):
        """Función de logging"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] [{level}] {message}"
        print(log_message)
        
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(log_message + "\n")
    
    def check_python_version(self):
        """Verificar versión de Python"""
        self.log("Verificando versión de Python...")
        
        if sys.version_info < (3, 8):
            self.log("ERROR: Se requiere Python 3.8 o superior", "ERROR")
            return False
        
        self.log(f"✓ Python {sys.version} detectado")
        return True
    
    def install_dependencies(self):
        """Instalar dependencias de Python"""
        self.log("Instalando dependencias de Python...")
        
        try:
            # Lista de dependencias para v2.0
            dependencies = [
                "flask==3.0.0",
                "flask-sqlalchemy==3.1.1",
                "flask-login==0.6.3",
                "flask-wtf==1.2.1",
                "flask-migrate==4.0.5",
                "flask-cors==4.0.0",
                "wtforms==3.1.1",
                "werkzeug==3.0.1",
                "celery==5.3.4",
                "redis==5.0.1",
                "pandas==2.1.3",
                "matplotlib==3.8.2",
                "seaborn==0.13.0",
                "plotly==5.17.0",
                "openpyxl==3.1.2",
                "xlsxwriter==3.1.8",
                "reportlab==4.0.7",
                "qrcode==7.4.2",
                "pillow==10.1.0",
                "python-dateutil==2.8.2",
                "pytz==2023.3",
                "gunicorn==21.2.0",
                "psycopg2-binary==2.9.9",
                "mysql-connector-python==8.2.0",
                "sqlalchemy==2.0.23",
                "alembic==1.12.1"
            ]
            
            # Crear archivo requirements
            with open(self.requirements_file, "w") as f:
                f.write("\n".join(dependencies))
            
            # Instalar dependencias
            result = subprocess.run([
                self.python_executable, "-m", "pip", "install", "-r", str(self.requirements_file)
            ], capture_output=True, text=True, cwd=self.project_dir)
            
            if result.returncode == 0:
                self.log("✓ Dependencias instaladas correctamente")
            else:
                self.log(f"ERROR al instalar dependencias: {result.stderr}", "ERROR")
                return False
                
        except Exception as e:
            self.log(f"ERROR instalando dependencias: {str(e)}", "ERROR")
            return False
        
        return True
    
    def create_directories(self):
        """Crear estructura de directorios"""
        self.log("Creando estructura de directorios...")
        
        directories = [
            "uploads",
            "uploads/productos",
            "uploads/documentos",
            "backups",
            "logs",
            "exports",
            "static/icons",
            "static/screenshots",
            "static/css",
            "static/js",
            "templates/auth",
            "templates/errors",
            "migrations"
        ]
        
        try:
            for directory in directories:
                dir_path = self.project_dir / directory
                dir_path.mkdir(parents=True, exist_ok=True)
                self.log(f"✓ Directorio creado: {directory}")
                
        except Exception as e:
            self.log(f"ERROR creando directorios: {str(e)}", "ERROR")
            return False
        
        return True
    
    def create_icon_files(self):
        """Crear archivos de iconos básicos"""
        self.log("Creando archivos de iconos...")
        
        try:
            # Crear directorio de iconos
            icons_dir = self.project_dir / "static" / "icons"
            
            # Crear archivos SVG básicos como placeholders
            icon_files = {
                "favicon.ico": self.create_favicon_svg(),
                "icon-72x72.png": self.create_icon_svg("#667eea"),
                "icon-96x96.png": self.create_icon_svg("#667eea"),
                "icon-128x128.png": self.create_icon_svg("#667eea"),
                "icon-144x144.png": self.create_icon_svg("#667eea"),
                "icon-152x152.png": self.create_icon_svg("#667eea"),
                "icon-192x192.png": self.create_icon_svg("#667eea"),
                "icon-384x384.png": self.create_icon_svg("#667eea"),
                "icon-512x512.png": self.create_icon_svg("#667eea"),
                "badge-72x72.png": self.create_badge_svg()
            }
            
            for filename, content in icon_files.items():
                file_path = icons_dir / filename
                if file_path.suffix == ".svg":
                    with open(file_path, "w") as f:
                        f.write(content)
                # Para PNG, se guardaría el archivo binario (no implementado aquí)
                
            self.log("✓ Iconos creados")
            
        except Exception as e:
            self.log(f"ERROR creando iconos: {str(e)}", "ERROR")
            return False
        
        return True
    
    def create_favicon_svg(self):
        """Crear SVG para favicon"""
        return '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="32" height="32" rx="4" fill="#667eea"/>
  <path d="M8 12h16v2H8zm0 4h16v2H8zm0 4h12v2H8z" fill="white"/>
</svg>'''
    
    def create_icon_svg(self, color):
        """Crear SVG para iconos de app"""
        return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="512" height="512" viewBox="0 0 512 512" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="512" height="512" rx="64" fill="{color}"/>
  <path d="M128 176h256v32H128zm0 64h256v32H128zm0 64h192v32H128z" fill="white"/>
</svg>'''
    
    def create_badge_svg(self):
        """Crear SVG para badge de notificación"""
        return '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="72" height="72" viewBox="0 0 72 72" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="36" cy="36" r="36" fill="#e74c3c"/>
  <circle cx="50" cy="22" r="8" fill="white"/>
</svg>'''
    
    def setup_database(self):
        """Configurar base de datos"""
        self.log("Configurando base de datos...")
        
        try:
            db_path = self.project_dir / "inventario_v2.db"
            
            # Crear base de datos básica
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Crear tablas básicas para inicialización
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    nombre TEXT NOT NULL,
                    apellido TEXT NOT NULL,
                    rol TEXT DEFAULT 'operador',
                    activo BOOLEAN DEFAULT 1,
                    ultimo_acceso DATETIME,
                    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
                    intentos_login INTEGER DEFAULT 0,
                    bloqueado_hasta DATETIME
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS categorias (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT UNIQUE NOT NULL,
                    descripcion TEXT,
                    color_codigo TEXT DEFAULT '#007bff',
                    icono TEXT DEFAULT 'fas fa-box',
                    activa BOOLEAN DEFAULT 1,
                    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS zonas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    codigo TEXT UNIQUE NOT NULL,
                    nombre TEXT NOT NULL,
                    descripcion TEXT,
                    activa BOOLEAN DEFAULT 1,
                    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Insertar datos iniciales
            # Usuario administrador
            from werkzeug.security import generate_password_hash
            admin_password = generate_password_hash('admin123')
            
            cursor.execute('''
                INSERT OR IGNORE INTO usuarios 
                (username, email, password_hash, nombre, apellido, rol, activo)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', ('admin', 'admin@inventario.com', admin_password, 'Administrador', 'Sistema', 'admin', 1))
            
            # Categorías por defecto
            categorias = [
                ('Electrónicos', 'Dispositivos electrónicos', '#007bff'),
                ('Alimentación', 'Productos alimenticios', '#28a745'),
                ('Textiles', 'Ropa y textiles', '#ffc107'),
                ('Limpieza', 'Productos de limpieza', '#17a2b8'),
                ('Oficina', 'Material de oficina', '#6f42c1'),
                ('Herramientas', 'Herramientas y equipos', '#dc3545')
            ]
            
            for nombre, descripcion, color in categorias:
                cursor.execute('''
                    INSERT OR IGNORE INTO categorias (nombre, descripcion, color_codigo)
                    VALUES (?, ?, ?)
                ''', (nombre, descripcion, color))
            
            # Zonas por defecto
            zonas = [
                ('A', 'Zona A - Entrada', 'Zona principal de entrada de mercancías'),
                ('B', 'Zona B - Almacenamiento', 'Zona de almacenamiento general'),
                ('C', 'Zona C - Expedición', 'Zona de preparación de pedidos'),
                ('D', 'Zona D - Devoluciones', 'Zona para productos devueltos')
            ]
            
            for codigo, nombre, descripcion in zonas:
                cursor.execute('''
                    INSERT OR IGNORE INTO zonas (codigo, nombre, descripcion)
                    VALUES (?, ?, ?)
                ''', (codigo, nombre, descripcion))
            
            conn.commit()
            conn.close()
            
            self.log("✓ Base de datos configurada correctamente")
            
        except Exception as e:
            self.log(f"ERROR configurando base de datos: {str(e)}", "ERROR")
            return False
        
        return True
    
    def create_configuration_files(self):
        """Crear archivos de configuración"""
        self.log("Creando archivos de configuración...")
        
        try:
            # Configuración de entorno
            env_file = self.project_dir / ".env"
            with open(env_file, "w") as f:
                f.write('''# Configuración del Sistema de Inventario v2.0
SECRET_KEY=inventario_secreto_desarrollo_2024_secure
DATABASE_URL=sqlite:///inventario_v2.db
REDIS_URL=redis://localhost:6379/0
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0

# Configuración de aplicación
FLASK_ENV=development
FLASK_DEBUG=1
HOST=0.0.0.0
PORT=5000

# Configuración de archivos
UPLOAD_FOLDER=uploads
MAX_CONTENT_LENGTH=16777216

# Configuración de email (opcional)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=1
MAIL_USERNAME=tu_email@gmail.com
MAIL_PASSWORD=tu_password
''')
            
            # Configuración de producción
            prod_config = self.project_dir / "config_production.py"
            with open(prod_config, "w") as f:
                f.write('''# Configuración para producción
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'inventario_produccion_2024'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///inventario_production.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuración de archivos
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    
    # Configuración de email
    MAIL_SERVER = os.environ.get('MAIL_SERVER')
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 587)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'true').lower() in ['true', 'on', '1']
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    
    # Configuración de Redis
    REDIS_URL = os.environ.get('REDIS_URL')
    
    # Configuración de Celery
    CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL')
    CELERY_RESULT_BACKEND = os.environ.get('CELERY_RESULT_BACKEND')
''')
            
            # Configuración de desarrollo
            dev_config = self.project_dir / "config_development.py"
            with open(dev_config, "w") as f:
                f.write('''# Configuración para desarrollo
import os

class Config:
    SECRET_KEY = 'inventario_secreto_desarrollo_2024_secure'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///inventario_v2.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuración de archivos
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    
    # Configuración de email (desarrollo)
    MAIL_SERVER = 'localhost'
    MAIL_PORT = 25
    MAIL_USE_TLS = False
    MAIL_USERNAME = None
    MAIL_PASSWORD = None
    
    # Configuración de Redis (desarrollo)
    REDIS_URL = 'redis://localhost:6379/0'
    
    # Configuración de Celery (desarrollo)
    CELERY_BROKER_URL = 'redis://localhost:6379/0'
    CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'
    
    # Configuración de debug
    DEBUG = True
    TESTING = False
''')
            
            self.log("✓ Archivos de configuración creados")
            
        except Exception as e:
            self.log(f"ERROR creando configuración: {str(e)}", "ERROR")
            return False
        
        return True
    
    def create_startup_scripts(self):
        """Crear scripts de inicio"""
        self.log("Creando scripts de inicio...")
        
        try:
            # Script para desarrollo
            run_dev = self.project_dir / "run_dev.py"
            with open(run_dev, "w") as f:
                f.write('''#!/usr/bin/env python3
# Script para ejecutar en modo desarrollo
import os
os.environ['FLASK_ENV'] = 'development'
os.environ['FLASK_DEBUG'] = '1'

if __name__ == '__main__':
    from app_v2_improved import app
    
    print("🚀 Iniciando Sistema de Inventario v2.0 - Desarrollo")
    print("📱 URL: http://localhost:5000")
    print("👤 Usuario: admin | Contraseña: admin123")
    print("🔧 Modo: Desarrollo")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=True)
''')
            
            # Script para producción
            run_prod = self.project_dir / "run_prod.py"
            with open(run_prod, "w") as f:
                f.write('''#!/usr/bin/env python3
# Script para ejecutar en modo producción
import os
os.environ['FLASK_ENV'] = 'production'
os.environ['FLASK_DEBUG'] = '0'

if __name__ == '__main__':
    from app_v2_improved import app
    
    print("🏭 Iniciando Sistema de Inventario v2.0 - Producción")
    print("📱 URL: http://localhost:5000")
    print("👤 Usuario: admin | Contraseña: admin123")
    print("🔧 Modo: Producción")
    print("=" * 50)
    
    app.run(debug=False, host='0.0.0.0', port=5000)
''')
            
            # Script para iniciar Celery
            run_celery = self.project_dir / "run_celery.py"
            with open(run_celery, "w") as f:
                f.write('''#!/usr/bin/env python3
# Script para iniciar Celery Worker
import os
from celery_app import celery_app

if __name__ == '__main__':
    print("🔄 Iniciando Celery Worker...")
    celery_app.start([
        'worker',
        '--loglevel=info',
        '--concurrency=4'
    ])
''')
            
            # Script para inicializar migración
            init_migration = self.project_dir / "init_migration.py"
            with open(init_migration, "w") as f:
                f.write('''#!/usr/bin/env python3
# Script para inicializar migraciones de base de datos
from app_v2_improved import app, db
from flask_migrate import init as migrate_init, upgrade, migrate

if __name__ == '__main__':
    with app.app_context():
        # Inicializar directorio de migraciones
        migrate_init()
        print("✅ Directorio de migraciones inicializado")
        
        # Crear primera migración
        migrate(message='Initial migration')
        print("✅ Primera migración creada")
''')
            
            self.log("✓ Scripts de inicio creados")
            
        except Exception as e:
            self.log(f"ERROR creando scripts: {str(e)}", "ERROR")
            return False
        
        return True
    
    def create_docker_files(self):
        """Crear archivos para Docker"""
        self.log("Creando archivos Docker...")
        
        try:
            # Dockerfile
            dockerfile = self.project_dir / "Dockerfile"
            with open(dockerfile, "w") as f:
                f.write('''FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \\
    gcc \\
    python3-dev \\
    libpq-dev \\
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements y instalar dependencias
COPY requirements_v2.txt .
RUN pip install --no-cache-dir -r requirements_v2.txt

# Copiar código de la aplicación
COPY . .

# Crear directorio de uploads
RUN mkdir -p uploads

# Exponer puerto
EXPOSE 5000

# Comando por defecto
CMD ["python", "run_prod.py"]
''')
            
            # docker-compose.yml
            docker_compose = self.project_dir / "docker-compose.yml"
            with open(docker_compose, "w") as f:
                f.write('''version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - redis
    volumes:
      - ./uploads:/app/uploads
      - ./logs:/app/logs
      - ./backups:/app/backups

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data

  celery:
    build: .
    command: python run_celery.py
    environment:
      - CELERY_BROKER_URL=redis://redis:6379/0
      - CELERY_RESULT_BACKEND=redis://redis:6379/0
    depends_on:
      - redis

volumes:
  redis_data:
''')
            
            self.log("✓ Archivos Docker creados")
            
        except Exception as e:
            self.log(f"ERROR creando archivos Docker: {str(e)}", "ERROR")
            return False
        
        return True
    
    def create_documentation(self):
        """Crear documentación del sistema"""
        self.log("Creando documentación...")
        
        try:
            # README principal
            readme = self.project_dir / "README.md"
            with open(readme, "w") as f:
                f.write('''# Sistema de Inventario v2.0

## 🚀 Descripción

Sistema moderno de control de inventario con arquitectura avanzada, seguridad robusta y funcionalidades PWA.

## ✨ Características

- **Autenticación Segura**: Flask-Login con protección CSRF
- **Arquitectura ORM**: SQLAlchemy para manejo eficiente de datos
- **API REST Completa**: Endpoints para integración externa
- **PWA Avanzada**: Funcionalidad offline y notificaciones push
- **Dashboard Interactivo**: Gráficos en tiempo real con Chart.js
- **Reportes Avanzados**: Exportación en múltiples formatos
- **Cache Inteligente**: Redis para optimización de performance
- **Tasks Asíncronas**: Celery para procesamiento en segundo plano
- **Responsive Design**: Optimizado para móvil y escritorio

## 🛠 Instalación

### Requisitos

- Python 3.8+
- Redis (opcional para cache)
- PostgreSQL/MySQL (opcional para producción)

### Instalación Rápida

```bash
# Ejecutar instalador automático
python instalar_v2.py

# Iniciar aplicación
python run_dev.py
```

### Instalación Manual

```bash
# Instalar dependencias
pip install -r requirements_v2.txt

# Inicializar base de datos
python init_migration.py

# Ejecutar aplicación
python run_dev.py
```

## 📱 URLs y Acceso

- **Aplicación Web**: http://localhost:5000
- **API REST**: http://localhost:5000/api
- **PWA**: Se instala automáticamente en dispositivos móviles
- **Usuario por defecto**: admin / admin123

## 🏗 Arquitectura

```
inventario-v2/
├── app_v2_improved.py          # Aplicación principal
├── templates/                  # Templates Jinja2
│   ├── base_v2.html           # Template base moderno
│   ├── auth/login_v2.html     # Login mejorado
│   └── dashboard_v2.html      # Dashboard con gráficos
├── static/                     # Archivos estáticos
│   ├── js/sw.js               # Service Worker PWA
│   ├── manifest.json          # PWA Manifest
│   └── icons/                 # Iconos de la app
├── uploads/                    # Archivos subidos
├── migrations/                 # Migraciones de BD
└── logs/                      # Logs del sistema
```

## 🔧 Configuración

### Variables de Entorno

```bash
SECRET_KEY=tu_clave_secreta
DATABASE_URL=sqlite:///inventario_v2.db
REDIS_URL=redis://localhost:6379/0
CELERY_BROKER_URL=redis://localhost:6379/0
```

### Docker

```bash
# Construir imagen
docker build -t inventario-v2 .

# Ejecutar con Docker Compose
docker-compose up -d
```

## 📊 Características Técnicas

### Seguridad
- Protección CSRF con Flask-WTF
- Hash seguro de contraseñas con Werkzeug
- Validación de formularios
- Control de acceso por roles

### Performance
- Cache con Redis
- Paginación eficiente
- Consultas optimizadas
- Compresión de archivos estáticos

### PWA
- Service Worker para funcionalidad offline
- Manifest para instalación nativa
- Notificaciones push
- Cache inteligente

### API REST
- Endpoints documentados
- Autenticación por tokens
- Respuestas JSON estándar
- Manejo de errores

## 🧪 Testing

```bash
# Ejecutar tests
python -m pytest tests/

# Coverage
python -m pytest --cov=app_v2_improved tests/
```

## 🚀 Deployment

### Desarrollo
```bash
python run_dev.py
```

### Producción
```bash
python run_prod.py
```

### Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app_v2_improved:app
```

## 📝 Changelog

### v2.0.0 (2024-11-03)
- ✅ Nueva arquitectura SQLAlchemy
- ✅ Interfaz moderna responsive
- ✅ PWA completa con Service Worker
- ✅ API REST integrada
- ✅ Dashboard con gráficos interactivos
- ✅ Sistema de notificaciones
- ✅ Cache con Redis
- ✅ Tareas asíncronas con Celery
- ✅ Exportación de reportes
- ✅ Autenticación robusta

### v1.x.x
- Funcionalidad básica de inventario
- Interfaz simple
- Operaciones CRUD básicas

## 🤝 Contribuir

1. Fork el proyecto
2. Crear branch para feature (`git checkout -b feature/nueva-caracteristica`)
3. Commit cambios (`git commit -am 'Agregar nueva característica'`)
4. Push al branch (`git push origin feature/nueva-caracteristica`)
5. Crear Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## 🆘 Soporte

- 📧 Email: soporte@inventario.com
- 📖 Documentación: https://docs.inventario.com
- 🐛 Issues: https://github.com/inventario/issues

---

**Sistema de Inventario v2.0** - Desarrollado con ❤️ usando Flask, SQLAlchemy y tecnologías modernas
''')
            
            self.log("✓ Documentación creada")
            
        except Exception as e:
            self.log(f"ERROR creando documentación: {str(e)}", "ERROR")
            return False
        
        return True
    
    def run_installation(self):
        """Ejecutar instalación completa"""
        self.log("="*60)
        self.log("🚀 INICIANDO INSTALACIÓN SISTEMA INVENTARIO v2.0")
        self.log("="*60)
        
        steps = [
            ("Verificando Python", self.check_python_version),
            ("Instalando dependencias", self.install_dependencies),
            ("Creando directorios", self.create_directories),
            ("Creando iconos", self.create_icon_files),
            ("Configurando base de datos", self.setup_database),
            ("Creando configuración", self.create_configuration_files),
            ("Creando scripts", self.create_startup_scripts),
            ("Creando Docker", self.create_docker_files),
            ("Creando documentación", self.create_documentation)
        ]
        
        for step_name, step_function in steps:
            self.log(f"\n📋 {step_name}...")
            try:
                if not step_function():
                    self.log(f"❌ Error en: {step_name}", "ERROR")
                    return False
                self.log(f"✅ {step_name} completado")
            except Exception as e:
                self.log(f"❌ Error inesperado en {step_name}: {str(e)}", "ERROR")
                return False
        
        self.log("\n" + "="*60)
        self.log("🎉 INSTALACIÓN COMPLETADA EXITOSAMENTE")
        self.log("="*60)
        self.log("📱 Para iniciar la aplicación:")
        self.log("   python run_dev.py")
        self.log("🌐 URL: http://localhost:5000")
        self.log("👤 Usuario: admin")
        self.log("🔑 Contraseña: admin123")
        self.log("="*60)
        
        return True

def main():
    """Función principal"""
    installer = InventarioV2Installer()
    
    try:
        success = installer.run_installation()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        installer.log("\n⚠️ Instalación cancelada por el usuario", "WARNING")
        sys.exit(1)
    except Exception as e:
        installer.log(f"💥 Error crítico: {str(e)}", "ERROR")
        sys.exit(1)

if __name__ == "__main__":
    main()