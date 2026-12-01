# Diario de cumbres

App personal para apuntar las cumbres que subes: fotos, retos, techos de España, récords y estadísticas.

- Funciona sin conexión y se puede instalar en el móvil (en iPhone: Compartir → Añadir a pantalla de inicio).
- No usa cuentas ni servidores: los datos y las fotos se guardan solo en el dispositivo.
- Sin cookies, sin analítica y sin peticiones a otros servidores: las tipografías Archivo y DM Mono van incluidas en la app.
- Para no perder nada, haz de vez en cuando una copia desde **Ajustes y datos**.
- Importa tracks GPX: rellena distancia, desnivel y tiempo, y dibuja el recorrido y el perfil.
- Imágenes para compartir: la ficha de cada cumbre y el resumen de tu año en la montaña.
- Tema claro, oscuro o automático.

Textos legales dentro de la app: [Privacidad y cookies](https://ignacioddv.github.io/diario-cumbres/#privacidad) · [Aviso legal](https://ignacioddv.github.io/diario-cumbres/#aviso-legal).

Las tipografías Archivo y DM Mono se distribuyen bajo la SIL Open Font License 1.1 (ver `fonts/OFL-Archivo.txt` y `fonts/OFL-DM-Mono.txt`).

Abrir la app: https://ignacioddv.github.io/diario-cumbres/

Para compartirla: [código QR](qr.png) (también dentro de la app, en **Ajustes y datos → Compartir la app**).

## Seguridad

Ver [SECURITY.md](SECURITY.md). Resumen: sin servidor ni dependencias externas, política de seguridad de contenido estricta y protección contra marcos.

## Actualizar

Al cambiar un `<script>` de `index.html`, ejecuta `python3 tools/actualizar-csp.py` (si no, el navegador bloqueará el script y la app no arrancará). Sube también el número de `VERSION` en `sw.js` (por ejemplo, de `cumbres-v1` a `cumbres-v2`) para que los móviles que ya la tienen instalada reciban la nueva versión.
