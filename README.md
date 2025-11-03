# Sistema de Control de Inventario Multiplataforma

Un sistema completo y multiplataforma para la gestión de inventarios, diseñado para funcionar en cualquier dispositivo (PC, tablet, móvil) con una interfaz web moderna y responsiva.

## 🌟 Características Principales

### ✅ Funcionalidades Core
- **Gestión de Productos**: Agregar, editar, buscar y categorizar productos
- **Control de Ubicaciones**: Sistema jerárquico de zonas y estanterías (B1, B2, C1, C2, D1, D2)
- **Movimientos de Inventario**: Registro de entradas, salidas y ajustes
- **Alertas de Stock**: Notificaciones automáticas de productos con stock bajo
- **Dashboard Interactivo**: Métricas y estadísticas en tiempo real
- **Mapa Visual**: Representación gráfica del almacén con ubicación de productos

### 📱 Multiplataforma
- **Interfaz Web**: Accesible desde cualquier navegador
- **Diseño Responsivo**: Optimizado para móvil, tablet y desktop
- **Compatible**: Windows, macOS, Linux, iOS, Android
- **Sin instalación**: Funciona directamente desde el navegador

### 🔧 Tecnología
- **Backend**: Python Flask + SQLite
- **Frontend**: Bootstrap 5 + JavaScript
- **Base de Datos**: SQLite (multiplataforma)
- **Interfaz**: Web moderna y responsive

## 📋 Requisitos del Sistema

### Requisitos Mínimos
- Python 3.7 o superior
- 100 MB de espacio libre en disco
- 512 MB de RAM
- Navegador web moderno (Chrome, Firefox, Safari, Edge)

### Sistemas Operativos Soportados
- ✅ Windows 10/11
- ✅ macOS 10.14+
- ✅ Linux (Ubuntu, CentOS, Debian)
- ✅ iOS (Safari)
- ✅ Android (Chrome)

## 🚀 Instalación Rápida

### Opción 1: Instalación Automática (Recomendada)

1. **Descargar el sistema**
   ```bash
   # Si tienes los archivos en una carpeta
   cd ruta/a/tu/carpeta
   ```

2. **Ejecutar instalación automática**
   ```bash
   python instalar_sistema.py
   ```

### Opción 2: Instalación Manual

1. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

2. **Crear base de datos**
   ```bash
   python crear_base_datos_inventario.py
   ```

3. **Migrar datos existentes** (opcional)
   ```bash
   python migrar_datos_existentes.py
   ```

4. **Ejecutar la aplicación**
   ```bash
   python app.py
   ```

## 🎯 Uso del Sistema

### 1. Acceso Inicial
- **URL**: http://localhost:5000
- **Usuario**: admin
- **Contraseña**: admin123

### 2. Dashboard Principal
- Vista general del inventario
- Productos con stock bajo
- Movimientos del día
- Estadísticas por zona

### 3. Gestión de Productos
- **Agregar Producto**: Botón "Nuevo Producto"
- **Buscar**: Usar filtros por categoría, zona, número
- **Editar**: Clic en el botón de edición
- **Ver Detalle**: Clic en el botón de vista

### 4. Movimientos de Inventario
- **Entrada**: Agregar stock
- **Salida**: Retirar stock
- **Ajuste**: Definir cantidad exacta
- **Historial**: Ver todos los movimientos por producto

### 5. Mapa del Almacén
- Vista visual de todas las zonas
- Ubicación exacta de productos
- Estados de stock por color
- Filtros por zona y tipo de stock

## 📊 Estructura de Datos

### Zonas del Almacén
- **B1, B2**: Zonas principales de almacén B
- **C1, C2**: Zonas principales de almacén C  
- **D1, D2**: Zonas principales de almacén D

### Formato de Ubicaciones
```
B1-1-01-0  = Zona B1, Estantería 1, Columna 1, Nivel 0
C2-7-05-0  = Zona C2, Estantería 7, Columna 5, Nivel 0
```

### Categorías de Productos
- **Válvulas**: Válvulas de varios tipos
- **Tornillería**: Tornillos, tuercas, elementos de fijación
- **Bombas**: Bombas y equipos de bombeo
- **Accesorios**: Accesorios y repuestos
- **Herramientas**: Herramientas y equipos
- **Eléctrico**: Material eléctrico
- **Otros**: Productos varios

## 🔧 Migración de Datos Existentes

### Archivos Soportados
- Excel (.xlsx) con hojas de productos
- Formato: Número, Descripción, Ubicación, Stock

### Proceso de Migración
1. Coloca tus archivos Excel en la carpeta `user_input_files/`
2. Ejecuta: `python migrar_datos_existentes.py`
3. Revisa los productos migrados en la interfaz web

### Archivos de Ejemplo Incluidos
- `Control_Productos_Estanterias.xlsx`
- `Proyec_Almacen_Zonas_Produc_01.xlsx`
- `Numero_ESTANTE_Zonas_Figuras_.xlsx`
- `ZONA_Articulos_Estantes.xlsx`
- `Plano_B1.xlsx`
- `Plano Bombas Borja.xlsx`

## 🌐 Acceso Remoto

### Desde la Red Local
1. Ejecuta: `python app.py`
2. En otros dispositivos, accede a: `http://[IP_DEL_SERVIDOR]:5000`
3. Para encontrar la IP:
   - Windows: `ipconfig` en CMD
   - Linux/Mac: `ifconfig` o `ip addr`

### Configuración para Acceso Remoto
```python
# En app.py, cambiar la última línea:
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)  # Permite acceso remoto
```

## 📱 Uso en Móviles

### Optimizaciones Incluidas
- Interfaz responsive que se adapta a pantallas pequeñas
- Menú hamburguesa para navegación
- Botones y controles táctiles optimizados
- Tablas con scroll horizontal

### Acciones Recomendadas
- Usar Chrome o Safari para mejor rendimiento
- Permitir rotación de pantalla para mejor visualización
- Agregar a pantalla de inicio para acceso rápido

## 🔒 Seguridad

### Características de Seguridad
- Contraseñas hasheadas (SHA-256)
- Sesiones seguras
- Validación de datos de entrada
- Prevención de inyección SQL

### Recomendaciones
- Cambiar la contraseña de admin por defecto
- Usar HTTPS en producción
- Realizar backups regulares de la base de datos
- Mantener actualizado el sistema

## 💾 Respaldo y Recuperación

### Backup de la Base de Datos
```bash
# Crear copia de seguridad
cp inventario.db inventario_backup_$(date +%Y%m%d).db

# Restaurar desde backup
cp inventario_backup_20240101.db inventario.db
```

### Backup Completo
```bash
# Crear backup completo
tar -czf inventario_backup_$(date +%Y%m%d).tar.gz *.db templates/ static/
```

## 🔧 Resolución de Problemas

### Problemas Comunes

#### Error: "No module named 'flask'"
```bash
pip install flask flask-sqlalchemy
```

#### Error: "Database is locked"
- Cerrar todas las aplicaciones que puedan estar usando la base de datos
- Reiniciar el sistema si es necesario

#### No aparecen productos en el mapa
- Verificar que los productos tengan ubicación asignada
- Ejecutar migración de datos nuevamente

#### Error de permisos en Linux/Mac
```bash
chmod +x *.py
```

### Logs y Depuración
- Activar modo debug: `app.run(debug=True)`
- Revisar mensajes en la consola del navegador
- Verificar logs del servidor

## 📈 Estadísticas y Reportes

### Métricas Disponibles
- Total de productos por zona
- Productos con stock bajo
- Movimientos por día/mes
- Valoración del inventario
- Productos más/menos movimentados

### Exportación de Datos
- Exportar a Excel desde la lista de productos
- Imprimir reportes desde el navegador
- Generar códigos QR para productos

## 🤝 Personalización

### Modificar Categorías
```sql
INSERT INTO categorias (nombre, descripcion, color_codigo) 
VALUES ('Nueva Categoria', 'Descripción', '#FF0000');
```

### Cambiar Colores
- Editar variables CSS en `templates/base.html`
- Personalizar esquemas de color

### Agregar Campos
- Modificar tabla de productos en la base de datos
- Actualizar formularios en las plantillas

## 📞 Soporte

### Documentación Adicional
- README completo incluido
- Comentarios en el código
- Ejemplos de uso

### Actualizaciones
- El sistema es modular y extensible
- Fácil agregar nuevas funcionalidades
- Base de datos versionable

## 📝 Notas de Versión

### v1.0.0 (Actual)
- Sistema base completo
- Interfaz web responsive
- Migración de datos desde Excel
- Mapa visual del almacén
- Gestión completa de inventario

### Próximas Características
- Generación de códigos QR
- App móvil nativa
- Integración con sistemas de compras
- Reportes automáticos por email
- Control de usuarios avanzado

## ⚖️ Licencia

Este sistema está diseñado para uso comercial y personal. Libre para modificar y distribuir.

---

## 🎉 ¡Empezar Ahora!

1. **Ejecuta**: `python instalar_sistema.py`
2. **Abre**: http://localhost:5000
3. **Login**: admin / admin123
4. **Explora**: ¡Tu sistema de inventario está listo!

**¡Gestiona tu inventario como un profesional desde cualquier dispositivo!** 🚀