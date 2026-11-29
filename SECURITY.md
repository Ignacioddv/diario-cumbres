# Seguridad

## Cómo está protegida la app

- **Sin servidor ni cuentas.** No hay base de datos, contraseñas ni API que atacar: los datos se guardan solo en el navegador de cada persona.
- **Política de seguridad de contenido (CSP) estricta.** Solo se ejecutan los scripts de `index.html` cuya huella SHA-256 está en la política. No se carga nada de otros servidores. Si cambias un script, ejecuta `python3 tools/actualizar-csp.py`.
- **Sin dependencias externas.** Ni librerías ni CDN: la tipografía va incluida en la app.
- **Datos tratados como texto.** Todo lo que escribe el usuario o llega en una copia de seguridad se escapa antes de mostrarse, y las copias se validan (tamaño, número de cumbres, formato de fotos y fechas) antes de restaurarse.
- **Protección contra marcos.** La app no arranca dentro de páginas ajenas, para evitar que alguien la incruste y engañe al usuario para que pulse botones.
- **Fotos sin metadatos.** Al guardarlas se vuelven a codificar y se elimina la ubicación GPS.
- **Sin referer** en los enlaces externos.

## Límites conocidos

- GitHub Pages no permite configurar cabeceras HTTP, así que la CSP va en una etiqueta `<meta>` (algunas directivas, como `frame-ancestors`, no funcionan ahí; por eso la protección contra marcos se hace con código).
- Todas las páginas de GitHub Pages de una misma cuenta comparten origen (`ignacioddv.github.io`) y, con él, el almacenamiento del navegador. No publiques en esta cuenta páginas con código de terceros en el que no confíes, o usa un dominio propio para la app.
- Los datos se guardan sin cifrar en el dispositivo: protégelo con bloqueo de pantalla.

## Informar de un problema

Si encuentras un fallo de seguridad, no abras una incidencia pública: usa **Security → Report a vulnerability** en este repositorio. Si esa opción no está disponible, abre una incidencia sin detalles técnicos pidiendo un canal privado.
