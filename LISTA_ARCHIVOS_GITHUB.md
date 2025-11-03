# Lista Exacta de Archivos para GitHub - Sistema de Inventario v2.0

## 📋 Archivos que DEBES subir a GitHub (En este orden):

### 1. Archivos Principales del Sistema
```
✅ app_simple.py           - Aplicación Flask principal (CORREGIDA)
✅ requirements.txt        - Dependencias Python
✅ Procfile                - Configuración para Railway
```

### 2. Base de Datos
```
✅ inventario_v2.db       - Base de datos SQLite con todos los productos
```

### 3. Plantillas HTML (Carpeta templates/)
```
✅ templates/
    ├── dashboard_simple.html
    ├── login_simple.html
    ├── productos_simple.html
    ├── detalle_producto_simple.html
    ├── configuracion_simple.html
    └── crear_usuario_simple.html
```

### 4. Archivos Estáticos (Carpeta static/)
```
✅ static/
    └── css/
        └── style.css      - Estilos de la aplicación
```

### 5. Documentación Opcional (pero recomendada)
```
✅ GUIA_INTERNET_DEPLOY.md    - Guía completa de despliegue
✅ README.md                  - Descripción del proyecto
```

## 🚀 Siguiente Paso: Despliegue en Railway

Una vez que tengas todos estos archivos en GitHub:

1. Ve a https://railway.app
2. Conecta tu cuenta de GitHub
3. Selecciona tu repositorio `sistema-inventario-v2`
4. Railway desplegará automáticamente en 5-10 minutos
5. Obtendrás una URL pública como: `https://tu-proyecto-xyz123.railway.app`

## ⚠️ Importante:
- El archivo `inventario_v2.db` contiene todos tus productos y datos
- La aplicación ya está configurada para acceso externo (`host='0.0.0.0'`)
- Las credenciales son: `admin` / `admin123`

## 📱 Tu Sistema estará accesible desde cualquier dispositivo con internet!