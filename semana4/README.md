# GPON Alert · Semana 4

Prototipo web adaptable a celular para consultar incidencias colectivas en una red GPON. Usa Django 5.2 LTS y SQLite. La demostración carga datos ficticios y se ejecuta en la computadora que aloja Django.

## Ejecutar en Windows

Abre PowerShell dentro de la carpeta `semana4`. Se necesita Python 3.10 o superior.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe preparar_demo.py
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py runserver
```

Abre http://127.0.0.1:8000/ con el usuario ficticio `operador.demo` y la contraseña `GponDemo2026!`. Si usas Linux o macOS, crea el entorno con `python3 -m venv .venv` y ejecuta los comandos con `.venv/bin/python`.

1. Inicia sesión y abre la alerta del puerto 1/1/1.
2. Comprueba que el detalle conserva la lectura válida de las 10:10 y avisa que el sondeo de las 10:15 falló. Los horarios están en hora de Santo Domingo.
3. En Historial, elige el puerto 1/1/2 y la fecha 15/12/2026. Debe aparecer un incidente resuelto en 40 minutos.
4. Cierra sesión y vuelve al panel. Debe aparecer el formulario de acceso.

## Crear la base del dominio por separado

Ejecuta `crear_bd.sql` sobre una base nueva. Con la consola SQLite instalada, abre `sqlite3 evidencia.sqlite3` desde esta carpeta y escribe:

```sql
.read crear_bd.sql
.tables
PRAGMA foreign_key_check;
PRAGMA integrity_check;
```

`preparar_demo.py` también ejecuta ese script en la primera inicialización de la aplicación. Luego aplica las migraciones de Django y crea tres cuentas ficticias. Se puede volver a ejecutar el inicializador sobre la misma base de demostración.

## Arquitectura Modelo–Plantilla–Vista

| Ubicación | Responsabilidad |
| --- | --- |
| `config/` | Ajustes, sesiones y rutas |
| `monitoreo/` | Modelos de inventario GPON, sondeos y lecturas |
| `alertas/` | Modelos de incidencias, vistas y filtros |
| `templates/` y `static/` | Pantallas, componentes compartidos y CSS adaptable |
| `docs/` | Diagramas y verificación de la entrega |

SQLite almacena fechas en UTC. Las vistas usan el ORM de Django para leer el esquema del dominio creado por el SQL. Las cuentas tienen el mismo acceso al panel de demostración. El sondeo SNMP y el motor que abre y cierra incidencias se integrarán con la OLT piloto en una etapa posterior. La comprobación de que cada lectura y vínculo corresponde al puerto correcto se incorporará al flujo de escritura.
