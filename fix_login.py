#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Solucion temporal: Version simplificada de app.py sin autenticacion
Para resolver el error @login_required
"""

# Leer el archivo original
with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Reemplazar todos los @login_required con comentarios
import re
content = re.sub(r'@login_required\s*\n', '# @login_required (comentado temporalmente)\n', content)

# Guardar la version simplificada
with open('app_simple.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Archivo 'app_simple.py' creado como solucion temporal.")
print("Para ejecutar la aplicacion:")
print("1. python app_simple.py")
print()
print("NOTA: Esta version desactiva temporalmente la autenticacion.")
print("Para activar la autenticacion, instale Flask-Login:")
print("pip install Flask-Login")