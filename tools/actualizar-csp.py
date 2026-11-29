#!/usr/bin/env python3
"""Recalcula la política de seguridad de contenido (CSP) de index.html.

La CSP solo deja ejecutar los scripts de la propia página cuya huella (SHA-256)
coincide exactamente. Si cambias cualquier <script> de index.html, ejecuta:

    python3 tools/actualizar-csp.py

y sube también index.html. Si no lo haces, el navegador bloqueará el script
modificado y la app no arrancará.
"""
import base64
import hashlib
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
HTML = RAIZ / 'index.html'

html = HTML.read_text(encoding='utf-8')
scripts = re.findall(r'<script>(.*?)</script>', html, re.S)
if not scripts:
    sys.exit('No se han encontrado scripts en index.html')

huellas = ' '.join(
    "'sha256-" + base64.b64encode(hashlib.sha256(s.encode('utf-8')).digest()).decode() + "'"
    for s in scripts
)

csp = '; '.join([
    "default-src 'self'",
    "script-src " + huellas,
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' blob: data:",
    "font-src 'self' data:",
    "connect-src 'self'",
    "manifest-src 'self'",
    "worker-src 'self'",
    "object-src 'none'",
    "base-uri 'none'",
    "form-action 'none'",
])

nuevo, n = re.subn(
    r'(<meta http-equiv="Content-Security-Policy" content=")[^"]*(">)',
    lambda m: m.group(1) + csp + m.group(2),
    html,
)
if n != 1:
    sys.exit('No se ha encontrado la etiqueta de la CSP en index.html')

HTML.write_text(nuevo, encoding='utf-8')
print(f'CSP actualizada con {len(scripts)} huellas de script.')
