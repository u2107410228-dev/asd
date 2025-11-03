# Guía Completa: Cómo Subir tu Sistema de Inventario v2.0 a GitHub

## Paso 1: Crear Cuenta en GitHub (Si no tienes una)

1. Ve a https://github.com
2. Haz clic en "Sign up" (Registrarse)
3. Completa el formulario:
   - **Username**: Elige un nombre de usuario único
   - **Email**: Tu correo electrónico
   - **Password**: Contraseña segura
4. Verifica tu cuenta por email

## Paso 2: Crear un Nuevo Repositorio

1. Inicia sesión en GitHub
2. Haz clic en el botón verde "New" o "+" → "New repository"
3. Completa los datos:
   - **Repository name**: `sistema-inventario-v2`
   - **Description**: `Sistema de Inventario v2.0 - Gestión completa de productos y categorías`
   - **Public**: Marca esta opción (necesario para Railway gratuito)
   - **Add a README file**: ✅ Sí (marca la casilla)
   - **Add .gitignore**: Selecciona "Python"
   - **Choose a license**: Selecciona "MIT License"
4. Haz clic en "Create repository"

## Paso 3: Subir los Archivos del Sistema de Inventario

### Opción A: Subir archivos individuales desde la interfaz web

1. En tu repositorio nuevo, haz clic en "uploading an existing file" o "Add file" → "Upload files"

2. **Sube estos archivos UNO POR UNO** (arrastra y suelta cada uno):

   **Archivos principales:**
   - `app_simple.py` - ✅ Aplicación Flask principal
   - `requirements.txt` - ✅ Dependencias Python
   - `Procfile` - ✅ Configuración para Railway
   - `inventario_v2.db` - ✅ Base de datos SQLite

   **Archivos de carpeta templates/:**
   - `templates/` (toda la carpeta con sus archivos):
     - `dashboard_simple.html`
     - `login_simple.html`
     - `productos_simple.html`
     - `detalle_producto_simple.html`
     - `configuracion_simple.html`
     - `crear_usuario_simple.html`

   **Archivos de carpeta static/ (si existe):**
   - `static/` (toda la carpeta con sus archivos):
     - `css/style.css`
     - `js/` (si existe)
     - `img/` (si existe)

   **Archivos de documentación:**
   - `GUIA_INTERNET_DEPLOY.md`
   - `preparar_internet.py`
   - `deploy_internet.py`

3. Para cada archivo:
   - Arrastra y suelta el archivo
   - Escribe un mensaje de commit: `Añadir [nombre del archivo]`
   - Haz clic en "Commit changes"

### Opción B: Usar Git desde la línea de comandos (más rápido)

Si tienes Git instalado:

```bash
# 1. Clonar tu repositorio
git clone https://github.com/TU-USERNAME/sistema-inventario-v2.git
cd sistema-inventario-v2

# 2. Copiar todos los archivos del workspace al directorio clonado
# (desde la carpeta /workspace/ al directorio del repositorio)

# 3. Añadir todos los archivos
git add .

# 4. Hacer commit
git commit -m "Añadir Sistema de Inventario v2.0 completo"

# 5. Subir al repositorio
git push origin main
```

## Paso 4: Verificar que Todos los Archivos Están Subidos

Tu repositorio debe contener exactamente estos archivos:

```
sistema-inventario-v2/
├── app_simple.py
├── requirements.txt
├── Procfile
├── inventario_v2.db
├── templates/
│   ├── dashboard_simple.html
│   ├── login_simple.html
│   ├── productos_simple.html
│   ├── detalle_producto_simple.html
│   ├── configuracion_simple.html
│   └── crear_usuario_simple.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/ (si existe)
├── README.md
├── .gitignore
└── LICENSE
```

## Paso 5: Consejos Importantes

### ✅ Archivos OBLIGATORIOS (necesarios para Railway):
- `app_simple.py` - La aplicación principal
- `requirements.txt` - Dependencias
- `Procfile` - Configuración de despliegue
- `inventario_v2.db` - Base de datos con datos

### ✅ Archivos RECOMENDADOS:
- Carpeta `templates/` completa
- Carpeta `static/` completa
- `README.md` con descripción del proyecto

### ❌ Archivos que NO necesitas subir:
- Archivos temporales (`*.pyc`)
- Carpetas `__pycache__/`
- Archivos de sistema (`.DS_Store`, etc.)

## Paso 6: Comprobar la Integridad

1. Verifica que tu repositorio se ve así:
   ```
   sistema-inventario-v2/
   ├── app_simple.py ✅
   ├── requirements.txt ✅
   ├── Procfile ✅
   ├── inventario_v2.db ✅
   └── templates/ ✅
   ```

2. Haz clic en `app_simple.py` para verificar que el código se subió correctamente

3. Haz clic en `requirements.txt` para verificar que las dependencias están presentes

## Paso 7: Listo para Railway

Una vez que todos los archivos estén subidos:

1. Tu URL de GitHub será: `https://github.com/TU-USERNAME/sistema-inventario-v2`
2. Esta URL la usarás en Railway para el despliegue
3. Railway detectará automáticamente que es un proyecto Python

## Solución de Problemas

### Error: "File too large"
- Algunos archivos de la base de datos pueden ser muy grandes
- Si `inventario_v2.db` es mayor a 100MB, elimínalo temporalmente y súbelo después

### Error: "File not found"
- Verifica que estás en la carpeta correcta del workspace
- Usa la interfaz web de GitHub si la línea de comandos es compleja

### Error: "Repository not found"
- Verifica que el nombre del repositorio sea exacto
- Verifica que sea público (no privado)

---

## Resumen Rápido

1. Crear cuenta GitHub → https://github.com
2. Crear repositorio público llamado `sistema-inventario-v2`
3. Subir archivos principales: `app_simple.py`, `requirements.txt`, `Procfile`, `inventario_v2.db`
4. Subir carpeta `templates/` completa
5. Subir carpeta `static/` completa
6. Verificar que todo se subió correctamente
7. ✅ Listo para Railway!

**¿Problemas?** Pregunta y te ayudo con el paso específico que necesites.