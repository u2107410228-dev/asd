# 🚀 GUÍA COMPLETA: SISTEMA DE INVENTARIO v2.0 EN INTERNET

## 🌐 OPCIONES PARA DESPLEGAR EN INTERNET

### **OPCIÓN 1: RAILWAY (GRATIS Y FÁCIL) - RECOMENDADO**

#### Paso 1: Crear cuenta en Railway
1. Ve a [railway.app](https://railway.app)
2. Crea una cuenta gratuita con GitHub

#### Paso 2: Crear nuevo proyecto
1. Click "New Project"
2. Selecciona "Deploy from GitHub repo"
3. Sube estos archivos a un repositorio GitHub:
   - `app_simple.py`
   - `requirements.txt`
   - Carpeta `templates/`
   - Carpeta `static/`
   - `inventario_v2.db`

#### Paso 3: Configurar Railway
1. Railway detectará automáticamente Python
2. Creará un `Procfile` automáticamente
3. Desplegará en minutos

#### Resultado:
- ✅ URL pública: `https://tu-proyecto.railway.app`
- ✅ Sistema accesible desde cualquier lugar
- ✅ Automático HTTPS/SSL
- ✅ Gratis hasta 500 horas/mes

---

### **OPCIÓN 2: RENDER (GRATIS)**

#### Pasos:
1. Ve a [render.com](https://render.com)
2. Crea cuenta gratuita
3. "New" → "Web Service"
4. Conecta tu repositorio GitHub
5. Configuración:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app_simple:app`
6. Click "Create Web Service"

#### Resultado:
- ✅ URL: `https://tu-app.onrender.com`
- ✅ SSL automático
- ✅ Gratis con limitaciones

---

### **OPCIÓN 3: HEROKU (DEVASTADO - NO RECOMENDADO)**
⚠️ Heroku ya no es gratuito. Usar Railway o Render en su lugar.

---

### **OPCIÓN 4: VERCEL (PARA FLASK - MANUAL)**

#### Pasos:
1. Instala Vercel CLI: `npm i -g vercel`
2. Crea `vercel.json`:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "app_simple.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app_simple.py"
    }
  ]
}
```
3. Ejecuta: `vercel --prod`

---

## 🛠️ PREPARACIÓN LOCAL

### Archivos necesarios para despliegue:
```
inventario-sistema/
├── app_simple.py           # ✅ Ya creado
├── requirements.txt        # ✅ Ya creado
├── inventario_v2.db        # ✅ Ya creado
├── templates/              # Carpeta completa
│   ├── login_simple.html
│   ├── dashboard.html
│   ├── productos_simple.html
│   ├── detalle_producto_simple.html
│   ├── base_v2.html
│   └── errors/
│       ├── 404.html
│       └── 500.html
├── static/                 # Carpeta de recursos
└── deploy_internet.py      # Script de despliegue
```

### Instrucciones de instalación:
```bash
# 1. Clonar o descargar archivos
# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Probar localmente
python app_simple.py

# 4. Desplegar en Railway/Render
```

---

## 🔧 CONFIGURACIÓN PARA PRODUCCIÓN

### Crear archivo `Procfile` (para Railway/Render):
```
web: gunicorn app_simple:app
```

### Variables de entorno opcionales:
```
FLASK_ENV=production
FLASK_DEBUG=False
```

---

## 🎯 RECOMENDACIÓN FINAL

### **USAR RAILWAY** - Es la mejor opción:
- ✅ Totalmente gratis
- ✅ Muy fácil de configurar
- ✅ Despliegue automático desde GitHub
- ✅ HTTPS automático
- ✅ Dominio personalizado disponible
- ✅ Soporte de bases de datos SQLite

### Pasos finales:
1. **Crear repositorio GitHub** con todos los archivos
2. **Usar Railway.app** para despliegue
3. **En 5 minutos** tendrás tu sistema en internet
4. **URL pública** para acceder desde cualquier lugar

---

## 📱 UNA VEZ DESPLEGADO

### Acceso al sistema:
- **URL pública** (proporcionada por Railway)
- **Usuario:** admin
- **Contraseña:** admin123

### Funcionalidades disponibles:
- ✅ Dashboard con métricas
- ✅ Gestión de productos
- ✅ Base de datos SQLite
- ✅ Autenticación de usuarios
- ✅ Interfaz moderna responsive

---

**¡Tu Sistema de Inventario v2.0 estará en internet en minutos!**