#!/usr/bin/env python3
"""
Preparador automático para despliegue del Sistema de Inventario v2.0
"""

import os
import shutil
from pathlib import Path

def crear_paquete_despliegue():
    """Crear paquete completo para despliegue en internet"""
    
    print("🚀 PREPARANDO SISTEMA DE INVENTARIO v2.0 PARA INTERNET")
    print("=" * 60)
    
    # Crear directorio para despliegue
    deploy_dir = Path("inventario-internet-deploy")
    if deploy_dir.exists():
        shutil.rmtree(deploy_dir)
    
    deploy_dir.mkdir()
    
    print("📁 Creando directorio de despliegue...")
    
    # Copiar archivos principales
    archivos_copiar = [
        "app_simple.py",
        "requirements.txt", 
        "inventario_v2.db",
        "Procfile",
        "GUIA_INTERNET_DEPLOY.md"
    ]
    
    for archivo in archivos_copiar:
        if Path(archivo).exists():
            shutil.copy2(archivo, deploy_dir)
            print(f"✅ {archivo} copiado")
        else:
            print(f"⚠️ {archivo} no encontrado")
    
    # Copiar directorio templates
    templates_src = Path("templates")
    if templates_src.exists():
        shutil.copytree(templates_src, deploy_dir / "templates")
        print("✅ templates/ copiado")
    else:
        print("⚠️ templates/ no encontrado")
    
    # Copiar directorio static si existe
    static_src = Path("static")
    if static_src.exists():
        shutil.copytree(static_src, deploy_dir / "static")
        print("✅ static/ copiado")
    else:
        print("ℹ️ static/ no encontrado (opcional)")
    
    # Crear README específico para despliegue
    readme_content = """# Sistema de Inventario v2.0 - Internet Deployment

## 🚀 DESPLIEGUE EN 3 PASOS

### 1. RAILWAY (RECOMENDADO)
- Ve a https://railway.app
- Crear cuenta gratuita con GitHub
- "New Project" → "Deploy from GitHub repo"
- Subir todos estos archivos a un repositorio
- Railway detectará Python y desplegará automáticamente

### 2. RENDER
- Ve a https://render.com  
- "New" → "Web Service"
- Conectar repositorio GitHub
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app_simple:app`

### 3. HEROKU
- Crear app: `heroku create`
- Desplegar: `git push heroku main`

## 📱 CREDENCIALES
- Usuario: admin
- Contraseña: admin123

## 🔧 ARCHIVOS INCLUIDOS
- app_simple.py: Aplicación Flask principal
- requirements.txt: Dependencias Python
- inventario_v2.db: Base de datos SQLite
- templates/: Templates HTML (incluye base_v2.html)
- Procfile: Configuración de despliegue

¡Sistema listo para internet en minutos!
"""
    
    (deploy_dir / "README-INTERNET.md").write_text(readme_content)
    
    print("\n🎉 ¡PAQUETE DE DESPLIEGUE CREADO!")
    print(f"📁 Directorio: {deploy_dir}")
    print("\n📋 ARCHIVOS INCLUIDOS:")
    for archivo in deploy_dir.rglob("*"):
        if archivo.is_file():
            print(f"   - {archivo.name}")
    
    print("\n🌐 PRÓXIMOS PASOS:")
    print("1. Crear cuenta en Railway.app")
    print("2. Subir carpeta 'inventario-internet-deploy' a GitHub")
    print("3. Conectar repositorio con Railway")
    print("4. ¡Sistema en internet en 5 minutos!")
    
    return deploy_dir

if __name__ == "__main__":
    paquete = crear_paquete_despliegue()
    print(f"\n✅ Preparación completada en: {paquete}")