# Verificación de la Semana 4

- `crear_bd.sql` ejecutado en SQLite 3.55.0 sobre una base vacía. Registros por tabla: OLT 3, Puerto PON 3, ONU 9, Sondeo 5, Lectura ONU 12, Incidencia 3 e Incidencia ONU 9.
- `PRAGMA foreign_key_check` sin conflictos y `PRAGMA integrity_check` devolvió `ok`. SQLite rechazó una ONU duplicada en el mismo puerto, una ONU huérfana, una segunda alerta activa para el mismo puerto y un cierre anterior a la apertura.
- `manage.py check` sin incidencias y módulos Python compilados con `compileall`.
- Chromium a 390 px de ancho. Se comprobó el rechazo de credenciales inválidas, la entrada al panel, la apertura del detalle, la última lectura válida ante un sondeo fallido, el filtro del historial, los resultados vacíos, los filtros inválidos y el bloqueo de vistas protegidas al cerrar sesión.
