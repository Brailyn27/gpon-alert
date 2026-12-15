# GPON Alert

Panel web adaptable a móviles para detectar posibles averías colectivas por puerto PON en una OLT piloto.

## Equipo Dominguez

Integrante único registrado en la Semana 2 — Brailyn Miguel Dominguez Marte. Análisis, desarrollo, pruebas y documentación.

## Tecnologías

Python, Django 5.2 LTS, PySNMP, SQLite, HTML5, CSS3 y JavaScript. Despliegue previsto en Debian con Apache, Gunicorn y systemd.

## Arquitectura MTV

MTV permite que una sola persona desarrolle el panel y las reglas en el mismo proyecto Django. Al separar el sondeo, abrir la pantalla varias veces no genera consultas adicionales a la OLT. Las lecturas guardadas permiten reproducir fallos con datos simulados y comprobar el comportamiento del panel antes de conectarlo al equipo piloto.

- config/ — Ajustes de Django y rutas del panel.
- monitoreo/ — Sondeo SNMP, validación de lecturas e inventario de ONU.
- alertas/ — Reglas de detección, incidencias y vistas del panel.
- templates/ y static/ — Plantillas HTML, estilos y JavaScript para el navegador móvil.
- tests/ y docs/ — Casos simulados, decisiones técnicas y tablero de tareas.

## Planificación

Consulta el [tablero](docs/tablero.md) y el [backlog](docs/backlog.md). Esta entrega contiene la estructura previa al desarrollo. No incluye una aplicación ejecutable ni datos reales de la red.
