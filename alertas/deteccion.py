from datetime import timedelta

from django.conf import settings

from monitoreo.models import LecturaOnu
from .models import Incidencia, IncidenciaOnu


def caidas(sondeo):
    return set(sondeo.lecturaonu_set.filter(estado="CAIDA").values_list("onu_id", flat=True))


def evaluar(anterior, actual):
    """Evalúa dos sondeos válidos consecutivos dentro de la transacción de escritura."""
    inicio = actual.fecha - timedelta(minutes=settings.GPON_VENTANA_MINUTOS)
    if anterior.fecha < inicio:
        return
    umbral = settings.GPON_UMBRAL
    antes, ahora = caidas(anterior), caidas(actual)
    activa = Incidencia.objects.filter(puerto=actual.puerto, cierre=None).first()
    if activa:
        if max(len(antes), len(ahora)) < umbral:
            activa.cierre = actual.fecha
            activa.save(update_fields=["cierre"])
        return

    comunes = antes & ahora
    if len(comunes) < umbral:
        return
    # Una lectura en línea dentro de la ventana acredita la transición.
    recientes = set(LecturaOnu.objects.filter(
        sondeo__puerto=actual.puerto, sondeo__resultado="VALIDO",
        sondeo__fecha__gte=inicio, sondeo__fecha__lt=anterior.fecha,
        onu_id__in=comunes, estado="EN_LINEA",
    ).values_list("onu_id", flat=True))
    if len(recientes) >= umbral:
        evento = Incidencia.objects.create(puerto=actual.puerto, apertura=actual.fecha)
        IncidenciaOnu.objects.bulk_create([
            IncidenciaOnu(incidencia=evento, onu_id=pk) for pk in recientes
        ])
