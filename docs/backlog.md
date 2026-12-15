# Historias propuestas para el piloto

El umbral de 3 es de prueba.

## HU-01 · Alta

Como operador, quiero iniciar sesión para consultar información de la red.

**Aceptación** — Sin sesión se solicita acceso. Una sesión válida abre el panel y al cerrarla se bloquea el detalle.

## HU-02 · Alta

Como administrador, quiero identificar cada ONU por OLT y puerto para agrupar las lecturas.

**Aceptación** — Dos ONU con el mismo número en puertos distintos conservan identidades separadas.

## HU-03 · Alta

Como operador, quiero conocer el último estado válido para distinguir una caída de un fallo de consulta.

**Aceptación** — Si falta la respuesta, se indica «Sin datos actuales», se conserva la última hora válida y se reinicia la secuencia de confirmación.

## HU-04 · Alta

Como operador, quiero detectar caídas simultáneas para investigar una posible avería colectiva.

**Aceptación** — Con umbral de prueba de 3, las mismas 3 ONU recién caídas en un puerto durante dos lecturas válidas seguidas abren una alerta. Dos en un puerto y una en otro no la abren.

## HU-05 · Alta

Como operador, quiero ver las alertas activas en el celular para priorizar la atención.

**Aceptación** — Cada evento aparece una vez con puerto, hora y cantidad afectada. Un tercer sondeo igual no lo duplica.

## HU-06 · Alta

Como técnico, quiero consultar el detalle para saber qué ONU debo revisar.

**Aceptación** — Al tocar una alerta se muestran las ONU afectadas de ese puerto y la hora de la última lectura válida.

## HU-07 · Alta

Como operador, quiero distinguir la recuperación para retirar las alertas resueltas.

**Aceptación** — Dos lecturas válidas seguidas por debajo del umbral cierran el evento y guardan la hora. Una lectura fallida no lo cierra.

## HU-08 · Media

Como supervisor, quiero buscar eventos anteriores para reconocer fallas recurrentes.

**Aceptación** — Al filtrar por puerto y fecha aparecen solo los eventos correspondientes, con apertura, cierre y duración si ya finalizaron.