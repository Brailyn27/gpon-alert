# GPON Alert

Panel Django 5.2 LTS para detectar posibles averías colectivas por puerto PON con datos simulados.

## Ejecución local en PowerShell

Desde la raíz, con Python 3.10 o superior instalado:

```powershell
py -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install -r requirements.txt
& $py preparar_demo.py
& $py manage.py simular aislada
& $py manage.py simular colectiva
& $py manage.py runserver 127.0.0.1:8000
```

Abre http://127.0.0.1:8000/ con el usuario local `operador.demo` y la contraseña `GponDemo2026!`. Las cuentas y la configuración de desarrollo son exclusivamente para uso local.

## Primer incremento funcional

Desde **Alertas activas**, abre el detalle de una incidencia. En **Seguimiento**, escribe una nota de hasta 300 caracteres y pulsa **Guardar nota**. La nota aparece en la misma pantalla con el usuario y la fecha. Recarga el detalle para comprobar que sigue guardada. También puedes consultar y registrar notas desde el detalle de una incidencia resuelta en **Historial**.

Si ya tienes una base de una ejecución anterior, vuelve a ejecutar `preparar_demo.py` para aplicar la migración de seguimiento y conservar tus registros.

## Procesamiento

- `preparar_demo.py` inicializa `gpon_alert.sqlite3` con `crear_bd.sql`, aplica las migraciones de Django y crea las cuentas de prueba. El SQL incluye una alerta activa en 1/1/1 y dos resueltas.
- `manage.py simular` registra sondeos a las 11:00, 11:05 y 11:10 del 15/12/2026 en hora de Santo Domingo. SQLite almacena UTC. La carga aislada afecta a una ONU en 1/1/2 y la colectiva a tres en 1/1/3. Repetir una carga idéntica conserva los registros.
- `monitoreo.sondeos.registrar` recibe un puerto, una fecha con zona horaria y un mapa completo de números de ONU a estados `EN_LINEA` o `CAIDA`. Un sondeo fallido se representa con `None` e interrumpe la confirmación.
- `alertas.deteccion` exige evidencia de estado en línea y dos sondeos válidos consecutivos con las mismas ONU caídas dentro de la ventana. Dos sondeos válidos consecutivos por debajo del umbral cierran la incidencia. Los parámetros son `GPON_UMBRAL` y `GPON_VENTANA_MINUTOS` en `config/settings.py`.
- El panel consulta SQLite sin generar sondeos. Actualiza la página después de cargar datos.

## Verificación

```powershell
& $py manage.py check
& $py manage.py test
```
