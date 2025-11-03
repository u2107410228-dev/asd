# 🚀 Instrucciones de Uso - Sistema Inventario v2.0

## ⚡ Instalación Rápida (5 minutos)

### Paso 1: Ejecutar Instalador Automático
```bash
python instalar_v2.py
```

### Paso 2: Iniciar Aplicación
```bash
python run_dev.py
```

### Paso 3: Acceder al Sistema
- **URL**: http://localhost:5000
- **Usuario**: `admin`
- **Contraseña**: `admin123`

---

## 🎯 Características Principales

### 🏠 Dashboard Interactivo
- Métricas en tiempo real
- Gráficos de distribución por categorías y zonas
- Alertas de stock bajo
- Actividad reciente del sistema
- Acciones rápidas

### 📦 Gestión de Productos
- **Búsqueda avanzada** con filtros múltiples
- **Código de barras** y SKU
- **Fotos** de productos
- **Ubicación visual** en almacén
- **Historial completo** de movimientos

### 📊 Reportes y Analytics
- **Gráficos interactivos** con Chart.js
- **Exportación** a PDF, Excel, CSV
- **Reportes automatizados** por email
- **KPIs** en tiempo real

### 📱 Aplicación Móvil (PWA)
- **Instalación automática** en móviles
- **Funciona offline**
- **Notificaciones push**
- **Navegación optimizada** para touch

### 🔐 Seguridad Empresarial
- **Autenticación robusta** con Flask-Login
- **Control de roles** (Admin, Supervisor, Operador)
- **Auditoría** de todos los movimientos
- **Backup automático**

---

## 🛠️ Comandos Útiles

### Desarrollo
```bash
# Iniciar en modo desarrollo
python run_dev.py

# Iniciar Celery para tareas en background
python run_celery.py

# Crear migración de base de datos
python init_migration.py
```

### Producción
```bash
# Iniciar en modo producción
python run_prod.py

# Con Docker
docker-compose up -d
```

### Base de Datos
```bash
# Resetear base de datos
rm inventario_v2.db
python instalar_v2.py

# Backup manual
cp inventario_v2.db backups/inventario_$(date +%Y%m%d).db
```

---

## 📱 Uso de la Aplicación Móvil

### Instalación en Móvil
1. Abrir http://localhost:5000 en el navegador del móvil
2. Tocar "Agregar a pantalla de inicio" cuando aparezca el prompt
3. La app se instalará como una aplicación nativa

### Funciones Móviles
- **📱 Pantalla de login optimizada**
- **📊 Dashboard con métricas rápidas**
- **📦 Búsqueda de productos por código/nombre**
- **📝 Registro de movimientos con botones grandes**
- **📸 Cámara para fotos de productos**
- **🔔 Notificaciones automáticas de stock bajo**

---

## 🎛️ Configuración Avanzada

### Variables de Entorno (.env)
```bash
# Clave secreta (cambiar en producción)
SECRET_KEY=tu_clave_super_secreta

# Base de datos (PostgreSQL recomendado en producción)
DATABASE_URL=postgresql://usuario:password@localhost/inventario

# Redis para cache y tareas
REDIS_URL=redis://localhost:6379/0

# Email para notificaciones
MAIL_SERVER=smtp.gmail.com
MAIL_USERNAME=tu_email@gmail.com
MAIL_PASSWORD=tu_password
```

### Configuración de Roles

#### Administrador
- ✅ Acceso total al sistema
- ✅ Gestión de usuarios
- ✅ Configuración del sistema
- ✅ Reportes avanzados

#### Supervisor
- ✅ Gestión de productos y movimientos
- ✅ Reportes estándar
- ✅ Sin configuración del sistema

#### Operador
- ✅ Registro de movimientos
- ✅ Consulta de productos
- ✅ Dashboard básico

#### Auditor
- ✅ Solo lectura
- ✅ Acceso a reportes
- ✅ Sin modificaciones

---

## 📊 Funcionalidades Avanzadas

### API REST
La API está disponible en `/api/` con endpoints para:
- `/api/productos` - Listar productos
- `/api/productos/<id>` - Detalle de producto
- `/api/estadisticas` - Métricas del sistema
- `/api/movimientos` - Registrar movimiento

### Integración con Navision
- Configuración en `/navision/configurar`
- Sincronización automática cada 5 minutos
- Soporte para productos, categorías y stock

### Exportación de Datos
- **PDF**: Reportes ejecutivos
- **Excel**: Datos para análisis
- **CSV**: Integración con otros sistemas
- **JSON**: Para APIs externas

---

## 🚨 Solución de Problemas

### Error: "ModuleNotFoundError"
```bash
# Reinstalar dependencias
pip install -r requirements_v2.txt
```

### Error: "Database locked"
```bash
# Reiniciar SQLite
pkill -f "python"
rm inventario_v2.db
python instalar_v2.py
```

### PWA no se instala
1. Verificar que el navegador soporte PWA
2. Limpiar cache del navegador
3. Verificar que `manifest.json` sea accesible

### Performance lenta
```bash
# Instalar Redis para cache
sudo apt install redis-server
redis-server

# Reiniciar aplicación
python run_dev.py
```

---

## 📈 Monitoreo y Logs

### Ubicación de Logs
```
📁 logs/
  📄 inventario.log - Log principal
  📄 error.log - Errores del sistema
  📄 access.log - Accesos de usuarios
  📄 celery.log - Tareas en background
```

### Métricas del Sistema
- Acceso directo desde Dashboard
- API endpoint `/api/estadisticas`
- Logs de performance en tiempo real

---

## 🔄 Migración desde v1.x

### Backup de Datos
1. Exportar productos en CSV desde v1.x
2. Hacer backup de base de datos
3. Instalar v2.0 con `instalar_v2.py`
4. Importar datos usando la API

### Script de Migración
```python
# Importar productos desde CSV
import csv
import requests

with open('productos_v1.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        response = requests.post('http://localhost:5000/api/productos', json=row)
```

---

## 🎓 Capacitación de Usuarios

### Para Administradores
1. **Configuración inicial** del sistema
2. **Gestión de usuarios** y roles
3. **Reportes avanzados** y exportación
4. **Configuración de Navision**

### Para Operadores
1. **Registro de movimientos** en web y móvil
2. **Búsqueda de productos** eficiente
3. **Uso de códigos de barras**
4. **Dashboard de trabajo diario**

### Para Supervisores
1. **Análisis de reportes** y métricas
2. **Gestión de stock** y alertas
3. **Supervisión de movimientos**
4. **Exportación de datos**

---

## 📞 Soporte y Contacto

### Documentación
- 📖 `README.md` - Documentación completa
- 📋 `MEJORAS_IMPLEMENTADAS_v2.md` - Detalles técnicos
- 🔧 `instalar_v2.py` - Instalación automática

### Logs y Debugging
- Todas las operaciones se registran en `/logs/`
- Modo debug activado por defecto en desarrollo
- Health check disponible en `/health`

### Actualizaciones
- Las actualizaciones se publican en GitHub
- Backup automático antes de cada actualización
- Rollback automático en caso de error

---

## ✅ Lista de Verificación Post-Instalación

- [ ] Sistema instalado y ejecutándose
- [ ] Usuario admin puede hacer login
- [ ] Dashboard muestra métricas
- [ ] PWA se instala en móvil
- [ ] API responde correctamente
- [ ] Backup automático configurado
- [ ] Logs se generan correctamente
- [ ] Notificaciones funcionan
- [ ] Reportes se exportan bien
- [ ] Integración con Navision testada

---

**🎉 ¡El Sistema de Inventario v2.0 está listo para transformar tu operación!**

Para soporte técnico, consulta la documentación completa en `MEJORAS_IMPLEMENTADAS_v2.md`